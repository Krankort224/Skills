"""Run a selected project-graph operation with a managed, pinned Graphify runtime."""
import argparse
from contextlib import contextmanager
import errno
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parent
PYTHON = {"win32": (3, 13), "linux": (3, 12)}
FLAGS = ["-I", "-B", "-X", "utf8"]
REQUIREMENTS = TOOLS / "graphify-requirements.txt"
IDENTITY = """
import json, platform, sys, sysconfig
print(json.dumps(dict(implementation=sys.implementation.name, version=list(sys.version_info),
                      platform=sys.platform, abi=sysconfig.get_platform(),
                      executable=sys.executable, prefix=sys.prefix, base=sys.base_prefix,
                      base_executable=sys._base_executable, build=platform.python_build())))
"""
INTEGRITY = """
from base64 import urlsafe_b64encode
import hashlib
import importlib.metadata as metadata
import json
from pathlib import Path
import sys

environment = Path(sys.prefix).resolve()
if (environment != Path(sys.argv[1]).resolve() or sys.prefix == sys.base_prefix
        or 'include-system-site-packages = false' not in (environment / 'pyvenv.cfg').read_text().lower().splitlines()):
    raise ValueError('Not an isolated managed virtual environment')
expected = {name.casefold() for name in json.loads(sys.argv[2])}
installed = [dist.metadata['Name'].casefold() for dist in metadata.distributions()]
if sorted(installed) != sorted(expected | {'pip'}):
    raise ValueError('Unexpected or missing runtime distributions')
for name in sorted(expected):
    dist = metadata.distribution(name)
    if not dist.files or not Path(dist.locate_file('')).resolve().is_relative_to(environment):
        raise ValueError('Missing install inventory or external distribution: ' + name)
    for file in dist.files:
        if file.hash is None:
            continue
        path = Path(file.locate()).resolve(strict=True)
        if not path.is_relative_to(environment) or path.stat().st_size != file.size:
            raise ValueError('Invalid installed file: ' + str(file))
        with path.open('rb') as stream:
            digest = hashlib.file_digest(stream, file.hash.mode).digest()
        if urlsafe_b64encode(digest).decode().rstrip('=') != file.hash.value:
            raise ValueError('Changed installed file: ' + str(file))
from graphify import detect, extract, paths, serve
"""


def operation(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    operations = ("status", "query", "refresh", "export", "compose")
    parser.add_argument("operation", choices=operations)
    if not argv or argv[0] not in operations:
        parser.parse_args(argv)
    if argv[0] == "refresh":
        import refresh_context_graph as selected
        options = argv[1:]
    else:
        import context_graph as selected
        options = argv
    return Path(selected.__file__), options, selected.parse_args(options)


def path_programs(name, *, allow_windowsapps=False):
    for directory in os.get_exec_path():
        path = Path(directory) / name
        if (path.is_absolute()
                and (allow_windowsapps or not any(part.casefold() == "windowsapps" for part in path.parts))
                and path.is_file()):
            yield path


def inspect_python(executable):
    result = subprocess.run([str(executable), *FLAGS, "-c", IDENTITY], check=True,
                            capture_output=True, encoding="utf-8", timeout=15)
    return json.loads(result.stdout)


def base_python():
    version = PYTHON[sys.platform]
    name = f"python{version[0]}.{version[1]}"
    candidates = [Path(getattr(sys, "_base_executable", sys.executable))]
    if sys.platform == "win32":
        # The Install Manager exposes py through WindowsApps. Only use its inventory command there.
        for launcher in dict.fromkeys(path_programs("py.exe", allow_windowsapps=True)):
            try:
                # Inventory only: requesting a tag directly can trigger automatic Python installation.
                listing = subprocess.run([str(launcher), "-0p"], check=True, capture_output=True,
                                         encoding="utf-8", errors="replace", timeout=15)
                for line in listing.stdout.splitlines():
                    match = re.fullmatch(r"\s*-(?:V:)?\S+\s+(?:\*\s+)?(.+)", line)
                    if match:
                        candidates.append(Path(match[1].strip('" ')))
            except (OSError, subprocess.SubprocessError):
                pass
        candidates.extend(path_programs(name + ".exe"))
        candidates.extend(path_programs("python.exe"))
    else:
        candidates.extend(path_programs(name))
    for path in dict.fromkeys(candidates):
        if not path.is_absolute() or not path.is_file():
            continue
        try:
            found = inspect_python(path)
        except (OSError, ValueError, subprocess.SubprocessError):
            continue
        if (found["implementation"] == "cpython" and found["platform"] == sys.platform
                and tuple(found["version"][:2]) == version and found["version"][3] == "final"
                and Path(found["prefix"]).resolve() == Path(found["base"]).resolve()):
            return found
    raise ValueError(f"No compatible installed {name.replace('python', 'CPython ')} found. "
                     "Expose an existing base interpreter on PATH (or in the Windows py inventory).")


def cache_root(args):
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", ""))
        if not base.is_absolute():
            raise ValueError("LOCALAPPDATA must name an absolute writable user directory")
    elif sys.platform == "linux":
        base = Path(os.environ.get("XDG_CACHE_HOME", ""))
        if not base.is_absolute():
            base = Path.home() / ".cache"
    else:
        raise ValueError("Managed Graphify supports Windows and Linux only")
    cache = base.resolve() / "Skills" / "graphify"
    hermes_home = os.environ.get("HERMES_HOME")
    if hermes_home and overlaps(cache, Path(hermes_home).expanduser().resolve()):
        raise ValueError("The managed cache must be outside the effective Hermes home (HERMES_HOME)")
    protected = [getattr(args, "root", None), getattr(args, "trio", None), TOOLS.parent, Path(sys.prefix), Path(sys.base_prefix),
                 Path.home() / ".hermes", base / "hermes"]
    source_checkout = next((directory for directory in TOOLS.parents if (directory / ".git").exists()), None)
    if source_checkout is None and TOOLS.parent.parent.name == "level-1":
        source_checkout = TOOLS.parents[2]
    protected.append(source_checkout)
    protected.extend(getattr(args, name, None) for name in ("policy", "stage", "structural", "plan", "labels", "inputs", "output_dir", "fragments_from"))
    protected.extend(record[1] for record in getattr(args, "records", ()))
    protected.extend(getattr(args, "fragment", None) or [])

    if cache.resolve() != cache or any(overlaps(cache, path.resolve()) for path in protected if path):
        raise ValueError("The managed cache must be outside project, graph, staging, Skills and host environments")
    return cache


def overlaps(a, b):
    return a.is_relative_to(b) or b.is_relative_to(a)


def cache_child(path):
    if path.resolve() != path:
        raise ValueError(f"Unexpected link in the managed cache: {path}")
    return path


@contextmanager
def preparation_lock(path):
    if sys.platform == "win32":
        import msvcrt

        def try_lock(stream):
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        def try_lock(stream):
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)

    with cache_child(path).open("a+b") as stream:
        deadline = time.monotonic() + 900
        while True:
            try:
                stream.seek(0)
                try_lock(stream)
                break
            except OSError as error:
                if error.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                    raise
                if time.monotonic() >= deadline:
                    raise ValueError(f"Timed out waiting for runtime preparation lock: {path}") from error
                time.sleep(0.2)
        yield


def venv_python(environment):
    if sys.platform == "win32":
        return cache_child(environment / "Scripts" / "python.exe")
    return cache_child(environment / "bin") / "python"


def process_environment(scratch):
    return dict(os.environ, TMP=str(scratch), TEMP=str(scratch), TMPDIR=str(scratch),
                GRAPHIFY_OUT=str(scratch / "native-cache"), GRAPHIFY_BACKEND="none",
                GRAPHIFY_QUERY_LOG_DISABLE="1", GIT_OPTIONAL_LOCKS="0",
                PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")


def diagnostic(message):
    print(f"Graphify runtime: {message}", file=sys.stderr, flush=True)


def install(environment, base, cache):
    # Upstream's test fixture paths can exceed Git for Windows' limit in a deeply nested pip checkout.
    with tempfile.TemporaryDirectory(prefix="p-", dir=cache, ignore_cleanup_errors=True) as directory:
        scratch = Path(directory)
        env = {name: value for name, value in process_environment(scratch).items()
               if not name.upper().startswith("PIP_")}
        env.update(PIP_CONFIG_FILE=os.devnull, GIT_TERMINAL_PROMPT="0")

        def run(command, purpose, timeout):
            result = subprocess.run(command, cwd=scratch, env=env, timeout=timeout, stdout=sys.stderr)
            if result.returncode:
                raise ValueError(f"{purpose} failed (exit {result.returncode}); see preparation diagnostics. "
                                 "Cold preparation needs venv/ensurepip, Git, GitHub and PyPI access, and a writable cache.")

        run([base["executable"], *FLAGS, "-m", "venv", str(environment)], "Creating the isolated venv", 120)
        pip = [str(venv_python(environment)), *FLAGS, "-m", "pip", "--disable-pip-version-check", "--no-input"]
        run([*pip, "install", "--no-cache-dir", "--no-compile", "--no-deps", "--index-url", "https://pypi.org/simple",
             "--retries", "1", "--timeout", "15", "-r", str(REQUIREMENTS)], "Installing the pinned packages", 600)
        run([*pip, "check"], "Checking dependency consistency", 30)


def verify_runtime(environment, base):
    executable = venv_python(environment)
    observed = inspect_python(executable)
    fields = ("version", "platform", "implementation", "abi", "build")
    if (any(observed[key] != base[key] for key in fields)
            or Path(observed["prefix"]).resolve() != environment
            or Path(observed["base"]).resolve() != Path(base["base"]).resolve()
            or Path(observed["base_executable"]).resolve() != Path(base["executable"]).resolve()):
        raise ValueError("Managed interpreter identity does not match the selected base Python")

    names = [re.split(r"\s*@\s*|==", line, maxsplit=1)[0] for line in
             REQUIREMENTS.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")]
    from refresh_context_graph import native
    with tempfile.TemporaryDirectory(prefix="verify-", dir=environment.parent.parent,
                                     ignore_cleanup_errors=True) as directory:
        env = process_environment(Path(directory))
        checked = subprocess.run([str(executable), *FLAGS, "-c", INTEGRITY, str(environment), json.dumps(names)],
                                 cwd=directory, env=env, capture_output=True, encoding="utf-8", timeout=60)
        if checked.returncode:
            raise ValueError("Runtime integrity check failed: " + " ".join(checked.stderr.splitlines()[-2:])[:700])
        profile = native("profile-check", dict(env, CONTEXT_TOOLS=str(TOOLS)), "graphify.md",
                         executable=executable, cwd=directory)
    return {"interpreter": observed, "profile": profile}


def runtime(cache, base):
    from context_text import canonical_utf8

    requirements = hashlib.sha256(canonical_utf8(REQUIREMENTS.read_bytes())).hexdigest()
    key = hashlib.sha256(json.dumps([1, base, requirements], sort_keys=True).encode()).hexdigest()[:24]
    slot = cache_child(cache / key)
    slot.mkdir(mode=0o700, parents=True, exist_ok=True)
    with preparation_lock(slot / "prepare.lock"):
        metadata = cache_child(slot / "ready.json")
        if metadata.exists():
            try:
                ready = json.loads(metadata.read_text(encoding="utf-8"))
                if not re.fullmatch(r"env-[a-z0-9_]+", ready["candidate"]):
                    raise ValueError("Invalid ready environment name")
                environment = cache_child(slot / ready["candidate"] / "venv")
                if (ready["requirements_sha256"] != requirements
                        or verify_runtime(environment, base) != ready["verified"]):
                    raise ValueError("Ready record no longer matches the verified environment")
                return environment
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
                diagnostic(f"rejecting cached environment ({error}); preparing a replacement without deleting it")
        elif any(slot.glob("env-*")):
            diagnostic("prior preparation never became ready; retaining it and preparing a fresh candidate")
        candidate = Path(tempfile.mkdtemp(prefix="env-", dir=slot))
        environment = candidate / "venv"
        environment.mkdir()
        diagnostic(f"preparing CPython {'.'.join(map(str, base['version'][:3]))} at {environment}")
        install(environment, base, cache)
        verified = verify_runtime(environment, base)
        pending = candidate / "ready.json"
        pending.write_text(json.dumps({"candidate": candidate.name, "requirements_sha256": requirements,
                                       "verified": verified}, indent=2), encoding="utf-8")
        pending.replace(metadata)
        diagnostic(f"verified and ready: {environment}")
        return environment


def main():
    script, options, args = operation(sys.argv[1:])
    try:
        cache = cache_root(args)
        base = base_python()
        if overlaps(cache, Path(base["base"]).resolve()):
            raise ValueError("The managed cache must be outside the base Python installation")
        environment = runtime(cache, base)
        with tempfile.TemporaryDirectory(prefix="request-", dir=cache, ignore_cleanup_errors=True) as directory:
            cmd = [str(venv_python(environment)), "-E", "-s", "-B", "-X", "utf8", str(script), *options]
            return subprocess.run(cmd, env=process_environment(Path(directory))).returncode
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, KeyboardInterrupt) as error:
        if isinstance(error, KeyboardInterrupt):
            error = ValueError("Interrupted; any unverified preparation will not be reused")
        print(json.dumps({"status": "blocked", "phase": "runtime", "detail": str(error)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
