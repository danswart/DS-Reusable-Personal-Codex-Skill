#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from common import MANIFEST, SKILL_ROOT, VERSION, sha256, write_manifest

HTML_VARIANTS = {"standalone-html", "html-report", "code-along", "analytical-report", "multi-html", "shiny"}
VARIANTS = sorted(HTML_VARIANTS | {"revealjs", "typst"})


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Create a Quarto project without overwriting existing files.")
    p.add_argument("--target", required=True, type=Path, help="New, empty project directory")
    p.add_argument("--variant", required=True, choices=VARIANTS)
    p.add_argument("--title", default="Standardized Project Files")
    p.add_argument("--features", default="", help="Comma-separated: dt,shiny,tigris,ggplot2,flextable")
    return p


def main() -> None:
    args = parser().parse_args()
    target = args.target.expanduser().resolve()
    if target.exists() and any(target.iterdir()):
        raise SystemExit(f"Refusing to overwrite nonempty target: {target}")
    target.mkdir(parents=True, exist_ok=True)
    features = sorted({x.strip().lower() for x in args.features.split(",") if x.strip()})
    if args.variant == "shiny" and "shiny" not in features:
        features.append("shiny")

    managed: list[dict] = []
    copies: list[tuple[Path, Path, str]] = []
    if args.variant in HTML_VARIANTS:
        for name in ("swart.css", "tachyons.min.css", "r-colors.css", "reference-backlinks.js", "reference-backlinks-loader.html"):
            rel = f"assets/project-support/html/{name}"
            copies.append((SKILL_ROOT / rel, target / name, rel))
        for name in ("quarto_setup.R", "quarto_styling.R"):
            rel = f"assets/project-support/R/{name}"
            copies.append((SKILL_ROOT / rel, target / "R" / name, rel))

    if args.variant in {"multi-html", "shiny"}:
        rel = "assets/templates/_quarto-html.yml"
        copies.append((SKILL_ROOT / rel, target / "_quarto.yml", rel))
        template = SKILL_ROOT / "assets/templates/standalone-html.qmd"
    elif args.variant == "revealjs":
        template = SKILL_ROOT / "assets/templates/revealjs.qmd"
    elif args.variant == "typst":
        template = SKILL_ROOT / "assets/templates/typst.qmd"
    else:
        template = SKILL_ROOT / "assets/templates/standalone-html.qmd"

    destinations = [dst for _, dst, _ in copies] + [target / "index.qmd", target / MANIFEST]
    conflicts = [str(path) for path in destinations if path.exists()]
    if conflicts:
        raise SystemExit("Refusing to overwrite existing files:\n" + "\n".join(conflicts))

    for src, dst, rel in copies:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        managed.append({"path": dst.relative_to(target).as_posix(), "source": rel, "installed_sha256": sha256(dst)})

    feature_r = ", ".join(json.dumps(x) for x in features)
    body = "Add document content here."
    content = template.read_text(encoding="utf-8").replace("{{TITLE}}", args.title.replace('"', '\\"')).replace("{{FEATURES_R}}", feature_r).replace("{{BODY}}", body)
    (target / "index.qmd").write_text(content, encoding="utf-8")

    manifest = {
        "schema_version": 1,
        "skill": "quarto-authoring-preferences",
        "skill_version": VERSION,
        "variant": args.variant,
        "features": features,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "managed_files": managed,
        "unmanaged_content": ["index.qmd"],
    }
    write_manifest(target, manifest)
    print(json.dumps({"status": "created", "target": str(target), "variant": args.variant, "features": features, "managed_files": [x["path"] for x in managed]}, indent=2))


if __name__ == "__main__":
    main()
