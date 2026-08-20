from __future__ import annotations

import hashlib
import json
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".codex-quarto-preferences.json"
VERSION = "1.0.0"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest(root: Path) -> dict:
    path = root / MANIFEST
    if not path.is_file():
        raise SystemExit(f"Not a managed project: missing {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def write_manifest(root: Path, data: dict) -> None:
    (root / MANIFEST).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def source_path(relative: str) -> Path:
    path = (SKILL_ROOT / relative).resolve()
    if SKILL_ROOT.resolve() not in path.parents:
        raise ValueError(f"Source escapes skill root: {relative}")
    return path
