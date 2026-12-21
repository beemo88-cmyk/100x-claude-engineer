#!/usr/bin/env python3
"""Install project-scoped 100x assets without overwriting existing files."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parent / "engine"
MANIFEST = ".opencode/x100-engine/install-manifest.json"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def dest_path(project, rel):
    target = project / rel
    if not target.is_relative_to(project):
        raise ValueError(f"Outside project: {rel}")
    for p in [target, *target.parents]:
        if p == project:
            break
        if p.is_symlink():
            raise ValueError(f"Symlink refused: {p}")
    return target

def payload():
    files = {}
    for src in sorted((HERE / "overlay").rglob("*")):
        if src.is_file():
            files[".opencode/" + src.relative_to(HERE / "overlay").as_posix()] = src.read_bytes()
    for src in sorted(ENGINE.rglob("*")):
        if src.is_file() and "__pycache__" not in src.parts and src.suffix in {".py", ".md"}:
            files[".opencode/x100-engine/" + src.relative_to(ENGINE).as_posix()] = src.read_bytes()
    files[".opencode/x100-engine/run.py"] = (HERE / "run.py").read_bytes()
    files[".opencode/x100-engine/LICENSE"] = (HERE.parent / "LICENSE").read_bytes()
    if len(files) < 40:
        raise ValueError("Incomplete source: use the complete repository or standalone ZIP.")
    return files

def install(project):
    files = payload()
    manifest = dest_path(project, MANIFEST)
    if manifest.exists():
        old = json.loads(manifest.read_text())
        if old != {k: digest(v) for k,v in files.items()}:
            raise ValueError("Different installation already exists. Uninstall it before updating.")
        for rel, data in files.items():
            path = dest_path(project, rel)
            if not path.is_file() or path.read_bytes() != data:
                raise ValueError(f"Installation was modified or incomplete: {rel}")
        print("Already installed; no changes.")
        return
    for rel in files:
        if dest_path(project, rel).exists():
            raise ValueError(f"Existing path would be overwritten: {rel}")
    created = []
    try:
        for rel, data in files.items():
            path = dest_path(project, rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                created.append(path)
                out.write(data)
        with manifest.open("x", encoding="utf-8") as out:
            created.append(manifest)
            json.dump({k: digest(v) for k,v in files.items()}, out, indent=2)
    except Exception:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        raise
    print(f"Installed {len(files)} files in {project}/.opencode. No configuration was overwritten.")

def uninstall(project):
    manifest = dest_path(project, MANIFEST)
    if not manifest.is_file():
        raise ValueError("No install manifest. Nothing removed.")
    known = payload()
    records = json.loads(manifest.read_text())
    if set(records) != set(known):
        raise ValueError("Unexpected manifest contents; manually review before removing anything.")
    for rel, sha in records.items():
        path = dest_path(project, rel)
        if path.exists() and (not path.is_file() or digest(path.read_bytes()) != sha or digest(known[rel]) != sha):
            raise ValueError(f"Modified file (nothing removed): {rel}")
    for rel in records:
        dest_path(project, rel).unlink(missing_ok=True)
    manifest.unlink()
    print("Removed installed files only; your source, configuration and .100x receipts remain.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install","uninstall"])
    parser.add_argument("--project", required=True, type=Path)
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error("Project must be an existing directory.")
    try:
        (install if args.action == "install" else uninstall)(project)
    except (OSError, ValueError) as exc:
        print(f"100x: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
