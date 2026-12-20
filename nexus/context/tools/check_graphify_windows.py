"""Windows-only managed Graphify trials with disposable inputs and raw receipts."""
from contextlib import contextmanager
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from threading import Thread
import time
import traceback

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from probe_graphify_recorded import replay_trial


ENTRY = TOOLS / "graphify_run.py"
FLAGS = ("-E", "-s", "-B", "-X", "utf8")


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inventory(root):
    return {path.relative_to(root).as_posix(): None if path.is_dir() else digest(path)
            for path in sorted(root.rglob("*"))}


class Receipts:
    def __init__(self, output, work):
        self.output = output
        self.work = work

    def start(self, name, argv, env, cwd=None):
        argv = [str(value) for value in argv]
        cwd = cwd or self.work
        receipt = self.output / (name + ".command.json")
        dump(receipt, {"argv": argv, "cwd": str(cwd)})
        print(name, json.dumps(argv), flush=True)
        stdout = self.output / (name + ".stdout.log")
        stderr = self.output / (name + ".stderr.log")
        with stdout.open("wb") as out, stderr.open("wb") as err:
            process = subprocess.Popen(argv, env=env, cwd=cwd, stdout=out, stderr=err)
        dump(receipt, {**read_json(receipt), "pid": process.pid})
        return process

    def stop(self, name, process, env):
        taskkill = Path(env["SYSTEMROOT"]) / "System32" / "taskkill.exe"
        self.run(name + "-taskkill", [taskkill, "/pid", process.pid, "/t", "/f"], env, timeout=30)

    def finish(self, name, process, env, expected, timeout):
        try:
            code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            self.stop(name, process, env)
            process.wait(timeout=15)
            raise
        finally:
            receipt = self.output / (name + ".command.json")
            dump(receipt, {**read_json(receipt), "exit": process.returncode, "expected_exit": expected})
        stdout = (self.output / (name + ".stdout.log")).read_text(encoding="utf-8", errors="replace")
        stderr = (self.output / (name + ".stderr.log")).read_text(encoding="utf-8", errors="replace")
        if expected is not None and code != expected:
            raise AssertionError(f"{name} exited {code}, expected {expected}\n{stdout}\n{stderr[-4000:]}")
        return stdout, stderr

    def run(self, name, argv, env, expected=0, timeout=200, cwd=None):
        process = self.start(name, argv, env, cwd)
        return self.finish(name, process, env, expected, timeout)


@contextmanager
def offline_proxy(receipts):
    attempts = []

    class Deny(BaseHTTPRequestHandler):
        def do_CONNECT(self):
            self.send_error(502, "Windows test proxy denies upstream transport")

        def log_request(self, code="-", size="-"):
            attempts.append({"method": self.command, "target": self.path, "status": code})

    with ThreadingHTTPServer(("127.0.0.1", 0), Deny) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}", attempts
        finally:
            server.shutdown()
            worker.join()
            dump(receipts.output / "offline-proxy.json", attempts)


def managed_env(env, cache, proxy=None):
    result = dict(env, LOCALAPPDATA=str(cache))
    if proxy:
        result.update(HTTP_PROXY=proxy, HTTPS_PROXY=proxy, ALL_PROXY=proxy, NO_PROXY="",
                      GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.proxy", GIT_CONFIG_VALUE_0=proxy)
    return result


def ready_record(cache):
    record, = (cache / "Skills" / "graphify").glob("*/ready.json")
    return record


def trial(receipts, base_python, bootstrap):
    work = receipts.work
    env = {key: value for key, value in os.environ.items()
           if key.upper() not in {"PYTHONHOME", "PYTHONPATH", "ISSUE24_FIXTURE"}}
    env.update(TEMP=str(work), TMP=str(work), TMPDIR=str(work), PYTHONUTF8="1")
    identity = ("import json,sys; print(json.dumps(dict(executable=sys.executable, "
                "version=list(sys.version_info), implementation=sys.implementation.name, platform=sys.platform)))")
    for name, executable in (("base-python", base_python), ("bootstrap-python", bootstrap)):
        observed = json.loads(receipts.run(name, [executable, *FLAGS, "-c", identity], env)[0])
        assert observed["implementation"] == "cpython" and observed["platform"] == "win32", observed
        version = observed["version"][:2]
        assert version >= [3, 10] and (version == [3, 13]) == (name == "base-python"), observed
    git = shutil.which("git", path=env["PATH"])
    assert git, "Git must be installed on the Windows host"
    receipts.run("git-version", [git, "--version"], env)
    manager = shutil.which("py.exe", path=env["PATH"])
    dump(receipts.output / "host-manager.json", {"discovered": manager, "qualification": "inventory observation"})
    if manager:
        receipts.run("host-manager-inventory", [manager, "-0p"], env, expected=None, timeout=30)
    # Select the real toolcache CPython via PATH so manager presence does not affect the cold fixture.
    directories = [path for path in os.get_exec_path(env) if not (Path(path) / "py.exe").is_file()]
    env["PATH"] = os.pathsep.join([str(base_python.parent), str(Path(git).parent), *directories])
    cache = work / "c"
    online = managed_env(env, cache)
    fixture = read_json(TOOLS / "graphify-semantic-cases.json")
    recorded = fixture["recorded_trials"]["parallel"]
    root, absent, stage = work / "project", work / "absent", work / "stage"
    for relative, contents in fixture["files"].items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8", newline="\n")
    policy = work / "policy.json"
    dump(policy, {"scope": recorded["plan"]["scope"], "exclusions": [], "authority_sources": []})
    original_inputs = {"project": inventory(root), "policy": digest(policy)}
    dump(receipts.output / "inputs-before.json", original_inputs)
    common = ["--root", root, "--policy", policy]
    initial = [bootstrap, "-B", "-X", "utf8", ENTRY]
    refresh = [*initial, "refresh", *common, "--trio", absent, "--stage", stage]
    missing = [*initial, "status", *common, "--trio", absent]
    assert not cache.exists()
    # A real cold install with overlapping launcher requests shares one lock and one ready slot.
    cold = receipts.start("cold-refresh", refresh, online)
    concurrent = receipts.start("cold-concurrent-status", missing, online)
    initial_refresh, cold_log = receipts.finish("cold-refresh", cold, online, 2, 900)
    initial_status, concurrent_log = receipts.finish("cold-concurrent-status", concurrent, online, 1, 900)
    assert json.loads(initial_status)["status"] == "missing", initial_status
    assert (cold_log + concurrent_log).count("verified and ready:") == 1, "Expected one successful installation"
    assert len(list((cache / "Skills" / "graphify").glob("*/env-*"))) == 1, "Expected a single cold candidate"
    result = json.loads(initial_refresh)
    assert result["status"] == "awaiting_semantics" and result["previous"] == "missing", result
    structural = Path(result["structural"])
    record = ready_record(cache)
    saved = read_json(record)
    dump(receipts.output / "runtime.json", saved)
    runtime = Path(saved["verified"]["interpreter"]["executable"])
    assert Path(saved["verified"]["interpreter"]["base_executable"]).resolve() == base_python.resolve()
    assert runtime != bootstrap and saved["verified"]["interpreter"]["version"][:2] == [3, 13], saved
    profile_code = ("import json,sys; from pathlib import Path; sys.path.insert(0,sys.argv[1]); "
                    "from validate_context_fragments import profile; print(json.dumps(profile(Path(sys.argv[1]))))")
    profile = json.loads(receipts.run("portable-profile", [runtime, *FLAGS, "-c", profile_code, TOOLS], env)[0])
    dump(receipts.output / "portable-profile.json", profile)
    shutil.copyfile(structural, receipts.output / "fixture-structural.json")
    plan = work / "plan.json"
    upgrade, fragments = replay_trial(recorded, fixture["files"], profile, structural)
    dump(plan, upgrade)
    assembly = [*refresh, "--plan", plan]
    for index, fragment in enumerate(fragments):
        fragment_path = work / f"fragment-{index}.json"
        dump(fragment_path, fragment)
        assembly.extend(("--fragment", fragment_path))
    members_receipt = json.loads(receipts.run("recorded-fixture-members", assembly, online, expected=2)[0])
    assert members_receipt["status"] == "awaiting_interpretation", members_receipt
    members = read_json(Path(members_receipt["members"]))
    labels = work / "labels.json"
    dump(labels, {"input_identity": members["input_identity"], "evidence_identity": members["evidence_identity"],
                  "communities": recorded["community_interpretation"]})
    sealed = json.loads(receipts.run("recorded-fixture-seal", [*assembly, "--labels", labels], online)[0])
    assert (sealed["status"], sealed["assessment"]) == ("current", "refreshed"), sealed
    trio = Path(sealed["trio"])
    shutil.copytree(trio, receipts.output / "fixture-trio")
    watched = {"trio": inventory(trio), **original_inputs}
    dump(receipts.output / "watched-before-reads.json", watched)
    ready_hash = digest(record)
    status = [*initial, "status", *common, "--trio", trio, "--need", "src/gate.py"]
    query = [*initial, "query", *common, "--trio", trio, "--seed", "src_gate_admit", "--target", "src_gate_usable",
             "--need", "src/gate.py", "--limit", "4"]

    with offline_proxy(receipts) as (proxy, attempts):
        warm = managed_env(env, cache, proxy)
        start_attempts = len(attempts)
        # Normal bootstrap with its own valid PYTHONHOME. The selected CPython must ignore it.
        home = dict(warm, PYTHONHOME=str(bootstrap.parent))
        current = json.loads(receipts.run("warm-status-bootstrap-home", status, home)[0])
        assert (current["status"], current["assessment"], current["generation"]) == ("current", "noop", sealed["generation"]), current
        poison = work / "poison"
        poison.mkdir()
        marker = poison / "unexpected-site"
        (poison / "sitecustomize.py").write_text(f"open({str(marker)!r}, 'w').close()\n", encoding="utf-8")
        poisoned = dict(warm, PYTHONHOME=str(work / "invalid-python-home"), PYTHONPATH=str(poison))
        dump(receipts.output / "controlled-environment.json", {
            "cache_LOCALAPPDATA": str(cache), "bootstrap_PYTHONHOME": home["PYTHONHOME"],
            "invalid_PYTHONHOME": poisoned["PYTHONHOME"], "ambient_PYTHONPATH": poisoned["PYTHONPATH"],
            "offline": {"mechanism": "process-local denied HTTP(S) proxy", "proxy": proxy},
        })
        answer = json.loads(receipts.run("warm-query-python-environment", [bootstrap, *FLAGS, *query[4:]], poisoned)[0])
        assert answer["status"] == "current" and answer["path"]["status"] == "resolved", answer
        assert "calls" in answer["path"]["detail"] and "EXTRACTED" in answer["path"]["detail"], answer
        loc = answer["query"]
        assert (loc["source_file"], loc["source_location"]) == ("src/gate.py", "L5"), loc
        source = (root / loc["source_file"]).read_text(encoding="utf-8").splitlines()
        assert source[4] == "def admit(grant, now_hour):" and "return usable(" in source[5], source
        dump(receipts.output / "source-follow-through.json", {"locator": loc, "lines": source[4:6]})
        assert not marker.exists(), "Ambient PYTHONPATH reached a managed child"
        local = work / "copy" / "context"
        shutil.copytree(TOOLS.parent, local, ignore=shutil.ignore_patterns("references", "__pycache__"))
        local_status = [bootstrap, "-B", "-X", "utf8", local / "tools" / ENTRY.name, *status[5:]]
        copied = json.loads(receipts.run("warm-local-copy", local_status, warm)[0])
        assert copied == current, copied
        unused = work / "noop-stage"
        no_op = json.loads(receipts.run("warm-refresh-noop", [*initial, "refresh", *common, "--trio", trio,
                                                           "--stage", unused], warm)[0])
        assert no_op["assessment"] == "noop" and not unused.exists(), no_op
        exported = work / "graphml"
        export = json.loads(receipts.run("warm-export-graphml", [*initial, "export", *common, "--trio", trio,
                                       "--format", "graphml", "--output-dir", exported], warm)[0])
        assert export["export"]["status"] == "exported" and (exported / "graph.graphml").is_file(), export
        shutil.copyfile(exported / "graph.graphml", receipts.output / "fixture.graphml")
        after_reads = {"project": inventory(root), "policy": digest(policy), "trio": inventory(trio)}
        dump(receipts.output / "watched-after-reads.json", after_reads)
        assert after_reads == watched and digest(record) == ready_hash
        assert len(attempts) == start_attempts, attempts

        # The new-cache request really reaches installation, and the process-local proxy refuses it.
        empty = work / "empty"
        start_attempts = len(attempts)
        blocked = json.loads(receipts.run("offline-empty", status, managed_env(env, empty, proxy), 1)[0])
        assert_runtime_refusal(blocked, "Installing the pinned packages")
        assert len(attempts) > start_attempts and not list(empty.rglob("ready.json")), attempts

        interrupt = work / "interrupt"
        interrupted_env = managed_env(env, interrupt, proxy)
        pending = receipts.start("interrupted-preparation", status, interrupted_env)
        deadline = time.monotonic() + 45
        candidates = []
        while pending.poll() is None and time.monotonic() < deadline:
            candidates = list(interrupt.glob("Skills/graphify/*/env-*"))
            if candidates:
                break
            time.sleep(0.05)
        if pending.poll() is None:
            receipts.stop("interrupted-preparation", pending, env)
        receipts.finish("interrupted-preparation", pending, env, None, 30)
        assert len(candidates) == 1 and pending.returncode != 0 and not list(interrupt.rglob("ready.json")), candidates
        retry, retry_log = receipts.run("retry-interrupted-offline", status, interrupted_env, 1)
        assert_runtime_refusal(json.loads(retry), "Installing the pinned packages")
        assert "prior preparation never became ready" in retry_log
        assert candidates[0].is_dir() and len(list(interrupt.glob("Skills/graphify/*/env-*"))) == 2

        corrupted = runtime.parent.parent / "Lib" / "site-packages" / "graphify" / "detect.py"
        before_corruption = digest(corrupted)
        with corrupted.open("ab") as output:
            output.write(b"\n# Controlled Windows fixture corruption\n")
        corrupt_hash = digest(corrupted)
        assert corrupt_hash != before_corruption
        corrupt_failure, rejected = receipts.run("offline-corrupt", status, warm, 1)
        assert_runtime_refusal(json.loads(corrupt_failure), "Installing the pinned packages")
        assert "rejecting cached environment" in rejected and digest(record) == ready_hash
        assert digest(corrupted) == corrupt_hash
        dump(receipts.output / "cache-faults.json", {"interrupted": [str(path) for path in candidates],
                     "prior_ready_sha256": ready_hash, "corrupted_path": str(corrupted),
                     "original_file_sha256": before_corruption, "damaged_file_sha256": corrupt_hash})
    recovered = json.loads(receipts.run("online-corrupt-recovery", status, online, timeout=810)[0])
    assert recovered["generation"] == sealed["generation"] and digest(corrupted) == corrupt_hash
    recovered_ready = read_json(record)
    assert recovered_ready["candidate"] != saved["candidate"], recovered_ready
    dump(receipts.output / "runtime.json", recovered_ready)
    dump(receipts.output / "runtime-initial.json", saved)
    recovered_python = recovered_ready["verified"]["interpreter"]["executable"]
    _, units = receipts.run("verified-runtime-unit", [recovered_python, *FLAGS, "-m", "unittest", "discover",
                            "-s", TOOLS, "-p", "test_graphify_run.py", "-v"], env)
    require_unittest_pass(units, "test_native_launcher_ignores_ambient_python_home_and_path")
    require_unittest_pass(units, "test_windowsapps_launcher_is_used_for_inventory_only")
    receipts.run("native-structure", [recovered_python, *FLAGS, TOOLS / "probe_graphify_structure.py"], env, timeout=400)
    _, refusal = receipts.run("bootstrap-refusal", [bootstrap, *FLAGS, "-m", "unittest", "-v",
                              "test_graphify_run.EntryPointTests.test_no_compatible_interpreter_is_not_a_graph_result"],
                              env, cwd=TOOLS)
    require_unittest_pass(refusal, "test_no_compatible_interpreter_is_not_a_graph_result")
    assert {"project": inventory(root), "policy": digest(policy), "trio": inventory(trio)} == watched


def assert_runtime_refusal(state, reason):
    assert (state["status"], state["phase"]) == ("blocked", "runtime") and reason in state["detail"], state


def require_unittest_pass(report, name):
    assert any(line.startswith(name + " (") and line.endswith(" ... ok") for line in report.splitlines()), report


def main():
    if sys.platform != "win32" or not __debug__:
        raise SystemExit("Run on Windows with assertions enabled.")
    base_python, bootstrap, output = (Path(argument).resolve() for argument in sys.argv[1:])
    # Keep the cache available to later steps of this disposable Windows job.
    work = Path(tempfile.mkdtemp(prefix="g24-", dir=os.environ["RUNNER_TEMP"])).resolve()
    try:
        trial(Receipts(output, work), base_python, bootstrap)
    except Exception:
        (output / "failure.txt").write_text(traceback.format_exc(), encoding="utf-8")
        raise
    finally:
        dump(output / "SHA256SUMS.json", {path.relative_to(output).as_posix(): digest(path)
                                        for path in sorted(output.rglob("*"))
                                        if path.is_file() and path.name != "SHA256SUMS.json"})


if __name__ == "__main__":
    main()
