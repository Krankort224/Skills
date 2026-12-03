"""Verify a publication-only commit materialization, without Git or source writes."""
import os
from pathlib import Path, PurePosixPath
import stat
from types import SimpleNamespace

from context_namespace import commit_id, git_objects, regular_blob


def portable(name, validator):
    validator._relative(name)
    if (PurePosixPath(name).as_posix() != name or
            any(x.casefold() == ".git" or x != x.rstrip(" .") for x in name.split("/")) or
            any(ord(c) < 32 or ord(c) == 127 or c in ':<>"|?*' for c in name) or
            (hasattr(os.path, "isreserved") and os.path.isreserved(name))):
        raise ValueError("Unsafe portable source path: " + name)
    return name


def regular(path):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError("Expected a real regular source file: " + path.name)
    return info


def verify_view(root, repository, source, validator):
    repository = Path(repository).resolve(strict=True)
    if (root.is_relative_to(repository) or repository.is_relative_to(root) or
            root.absolute() != root.resolve(strict=True) or not root.is_dir()):
        raise ValueError("Use a separate real source view outside the Git transaction root")
    read = git_objects(repository)
    if read("cat-file", "-t", commit_id(source)).strip() != b"commit":
        raise ValueError("Source ID does not identify a commit")
    expected = {}
    for entry in read("ls-tree", "-r", "-t", "-z", "--full-tree", source).split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, kind, oid = header.split()
        path = portable(name.decode("utf-8"), validator)
        commit_id(oid.decode("ascii"))
        if (mode, kind) not in ((b"040000", b"tree"), (b"100644", b"blob"), (b"100755", b"blob")):
            raise ValueError("Unsupported source tree mode (links/gitlinks are not materialized): " + path)
        if kind == b"blob" and validator._is_sensitive(root / path):
            raise ValueError("Tracked sensitive files are not supported in a full source view")
        expected[path] = (mode, oid.decode("ascii"))

    def walk_error(error):
        raise error

    seen = set()
    for directory, dirs, names in root.walk(on_error=walk_error):
        for name in (*dirs, *names):
            path = directory/name
            rel = path.relative_to(root).as_posix()
            mode, oid = expected.get(rel, (None, None))
            if mode is None:
                raise ValueError("Unexpected path in immutable source view: " + rel)
            info = path.lstat()
            if mode == b"040000":
                if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
                    raise ValueError("Expected a real source directory: " + rel)
            else:
                regular(path)
                if os.name != "nt" and bool(info.st_mode & stat.S_IXUSR) != (mode == b"100755"):
                    raise ValueError("Source view executable mode differs from Git: " + rel)
                if info.st_size > validator.MAX_BYTES or info.st_size != int(read("cat-file", "-s", oid)):
                    raise ValueError("Source view size differs from Git or exceeds the supported bound: " + rel)
                if validator.read_bounded(path) != read("cat-file", "blob", oid):
                    raise ValueError("Source view bytes differ from Git: " + rel)
            seen.add(rel)
    if seen != expected.keys():
        raise ValueError("Missing paths in immutable source view: " + ", ".join(sorted(expected.keys() - seen)[:4]))


def verify_inputs(root, tools, repository, source, policy_path, validator):
    """Attest exact committed input inventory, explicit policy and effective installed profile."""
    from context_graph import current_policy

    verify_view(root, repository, source, validator)
    tools = tools.resolve(strict=True)
    if not tools.is_relative_to(root):
        tool_read = git_objects(Path(os.environ["CONTEXT_TOOL_GIT_ROOT"]))
        tool_commit = commit_id(os.environ["CONTEXT_TOOL_COMMIT"])
        if tool_read("cat-file", "-t", tool_commit).strip() != b"commit":
            raise ValueError("Tool ID does not identify a commit")
        prefix = portable(os.environ["CONTEXT_TOOL_PATH"], validator)
        for file in ("tools/validate_context_fragments.py", "tools/graphify-requirements.txt",
                     "tools/graphify-build.md", "tools/graphify.md", "operations/graphify/build.md",
                     "tools/view_legend.py", "tools/context_graph.py", "tools/context_namespace.py",
                     "tools/context_source_view.py", "tools/context_text.py"):
            regular(tools.parent/file)
            if validator.read_bounded(tools.parent/file) != regular_blob(tool_read, tool_commit, prefix + "/" + file, validator):
                raise ValueError("Installed tool bytes differ from origin: " + file)
    policy_file = root / portable(policy_path, validator)
    regular(policy_file)
    policy = current_policy(SimpleNamespace(use_recorded_policy=False, policy=policy_file), {}, validator)
    options = {"derived_paths": policy["derived_paths"]} if "derived_paths" in policy else {}
    selected = validator.snapshot(root, policy["exclusions"], policy["authority_sources"],
                                  scope=policy["scope"], semantic_exclusions=policy.get("semantic_exclusions", []), limits=policy.get("limits"), **options)
    return validator.portable_snapshot(selected), validator.profile(tools)


def verify_build(root, tools, validator):
    """Direct recipe only; managed operations never receive these commit-view inputs."""
    if "CONTEXT_GIT_ROOT" not in os.environ:
        return None
    source = os.environ.get("CONTEXT_SOURCE_COMMIT", os.environ["CONTEXT_EXPECTED"])
    snapshot, profile = verify_inputs(root, tools, os.environ["CONTEXT_GIT_ROOT"], source,
                                      os.environ["CONTEXT_SOURCE_POLICY"], validator)
    return source, snapshot, profile
