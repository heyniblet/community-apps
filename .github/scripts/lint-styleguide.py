#!/usr/bin/env python3
"""Enforce styleguide rules for modified community apps."""

from __future__ import annotations

import re
import sys
from pathlib import Path

TOGGLE_ID_RE = re.compile(
    r"schema\.Toggle\s*\([^)]*?id\s*=\s*['\"]([^'\"]+)['\"]", re.DOTALL
)
BASE64_INLINE_RE = re.compile(r"base64\.decode\s*\(\s*(?:'''|\"\"\"|['\"])[A-Za-z0-9+/=\s]{200,}")


def parse_simple_yaml(text: str) -> dict[str, str]:
    data: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped == "---":
            continue
        if ":" in stripped and not line.startswith((" ", "\t", "-")):
            key, val = stripped.split(":", 1)
            data[key.strip()] = val.strip().strip("'\"")
    return data


def lint_app(app_dir: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = app_dir / "manifest.yaml"
    if not manifest_path.is_file():
        return [f"{app_dir}: missing manifest.yaml"]

    manifest = parse_simple_yaml(manifest_path.read_text(encoding="utf-8"))
    dir_name = app_dir.name
    pkg = manifest.get("packageName", "")
    if pkg and pkg != dir_name:
        errors.append(
            f"{manifest_path}: packageName '{pkg}' must match directory name '{dir_name}'"
        )

    file_name = manifest.get("fileName", "")
    if not file_name or not (app_dir / file_name).is_file():
        errors.append(f"{manifest_path}: fileName '{file_name}' not found in {app_dir}")

    preview_1x = app_dir / f"{dir_name}.webp"
    if not preview_1x.is_file():
        errors.append(f"{app_dir}: missing 1x preview image {preview_1x.name}")

    if manifest.get("supports2x", "").lower() == "true":
        preview_2x = app_dir / f"{dir_name}@2x.webp"
        if not preview_2x.is_file():
            errors.append(f"{app_dir}: supports2x is true but missing {preview_2x.name}")

    for star in sorted(app_dir.glob("*.star")):
        src = star.read_text(encoding="utf-8", errors="ignore")
        for toggle_id in TOGGLE_ID_RE.findall(src):
            if re.search(rf"\bconfig\.get\s*\(\s*['\"]{re.escape(toggle_id)}['\"]", src):
                errors.append(
                    f"{star}: toggle '{toggle_id}' must be read with config.bool(), not config.get()"
                )
        if BASE64_INLINE_RE.search(src):
            errors.append(
                f"{star}: avoid large inline base64 images; load external image files via load(..., 'file')"
            )

    return errors


def main(argv: list[str]) -> int:
    if not argv:
        return 0
    all_errors: list[str] = []
    for raw in argv:
        target = Path(raw)
        if target.is_dir():
            all_errors.extend(lint_app(target))
    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
