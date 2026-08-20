#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from common import VERSION, load_manifest, sha256, source_path, write_manifest


def main() -> None:
    p = argparse.ArgumentParser(description="Synchronize managed support files without overwriting local modifications.")
    p.add_argument("--target", required=True, type=Path)
    args = p.parse_args()
    root = args.target.expanduser().resolve()
    manifest = load_manifest(root)
    results = {"updated": [], "unchanged": [], "conflicts": [], "errors": []}

    for record in manifest.get("managed_files", []):
        dest = root / record["path"]
        src = source_path(record["source"])
        if not src.is_file():
            results["errors"].append({"path": record["path"], "reason": "skill source missing"})
            continue
        upstream = sha256(src)
        installed = record.get("installed_sha256")
        local = sha256(dest) if dest.is_file() else None
        if local == upstream:
            record["installed_sha256"] = upstream
            results["unchanged"].append(record["path"])
        elif local == installed:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            record["installed_sha256"] = upstream
            results["updated"].append(record["path"])
        else:
            candidate = dest.with_name(dest.name + ".codex-new")
            suffix = 1
            while candidate.exists():
                candidate = dest.with_name(f"{dest.name}.codex-new.{suffix}")
                suffix += 1
            shutil.copy2(src, candidate)
            results["conflicts"].append({"path": record["path"], "candidate": candidate.relative_to(root).as_posix(), "local_sha256": local, "installed_sha256": installed, "upstream_sha256": upstream})

    manifest["skill_version"] = VERSION
    write_manifest(root, manifest)
    print(json.dumps(results, indent=2))
    if results["errors"]:
        raise SystemExit(2)
    if results["conflicts"]:
        raise SystemExit(3)


if __name__ == "__main__":
    main()
