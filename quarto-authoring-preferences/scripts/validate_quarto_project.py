#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

from common import MANIFEST, load_manifest, sha256

SECRET = re.compile(r"(?i)(api[_-]?key|password|passwd|secret|access[_-]?token)\s*[:=]\s*['\"]?[^\s'\"]+")
ABSOLUTE = re.compile(r"(?m)(/Users/[^\s'\"]+|[A-Za-z]:\\\\[^\s'\"]+)")


def main() -> None:
    p = argparse.ArgumentParser(description="Validate a managed Quarto project and optionally render it.")
    p.add_argument("--target", required=True, type=Path)
    p.add_argument("--render", action="store_true")
    args = p.parse_args()
    root = args.target.expanduser().resolve()
    manifest = load_manifest(root)
    report = {"manifest": MANIFEST, "missing": [], "modified": [], "credential_findings": [], "absolute_paths": [], "render": "not requested"}

    for item in manifest.get("managed_files", []):
        path = root / item["path"]
        if not path.is_file():
            report["missing"].append(item["path"])
        elif sha256(path) != item.get("installed_sha256"):
            report["modified"].append(item["path"])

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.name.endswith(".html") or path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if SECRET.search(text):
            report["credential_findings"].append(path.relative_to(root).as_posix())
        if ABSOLUTE.search(text):
            report["absolute_paths"].append(path.relative_to(root).as_posix())

    qmds = list(root.glob("*.qmd"))
    if not qmds:
        report["missing"].append("*.qmd")
    if args.render:
        quarto = shutil.which("quarto")
        if not quarto:
            report["render"] = "skipped: quarto not found"
        else:
            command = [quarto, "render"]
            if not (root / "_quarto.yml").is_file() and qmds:
                command.append(qmds[0].name)
            proc = subprocess.run(command, cwd=root, text=True, capture_output=True)
            report["render"] = {"returncode": proc.returncode, "stdout": proc.stdout[-4000:], "stderr": proc.stderr[-4000:]}

    print(json.dumps(report, indent=2))
    render_failed = isinstance(report["render"], dict) and report["render"]["returncode"] != 0
    if report["missing"] or report["credential_findings"] or report["absolute_paths"] or render_failed:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
