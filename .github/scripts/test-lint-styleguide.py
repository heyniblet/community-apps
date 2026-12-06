#!/usr/bin/env python3
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "lint-styleguide.py"
SPEC = importlib.util.spec_from_file_location("lint_styleguide", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MOD)


class LintStyleguideTest(unittest.TestCase):
    def _make_app(self, root: Path, name: str, star: str, manifest: str, preview2x: bool = False) -> Path:
        app = root / name
        app.mkdir()
        (app / "manifest.yaml").write_text(manifest, encoding="utf-8")
        (app / f"{name}.star").write_text(star, encoding="utf-8")
        (app / f"{name}.webp").write_bytes(b"RIFF")
        if preview2x:
            (app / f"{name}@2x.webp").write_bytes(b"RIFF")
        return app

    def test_valid_app_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            app = self._make_app(
                Path(tmp),
                "demo",
                'def main(config):\n    v = config.bool("enabled")\n    return []\n'
                'def get_schema():\n    return schema.Schema(fields=[schema.Toggle(id="enabled", name="E", desc="D", icon="i", default=True)])\n',
                "id: demo\nfileName: demo.star\npackageName: demo\nsupports2x: true\n",
                preview2x=True,
            )
            self.assertEqual(MOD.lint_app(app), [])

    def test_catches_toggle_config_get_and_missing_2x_and_base64(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            app = self._make_app(
                Path(tmp),
                "demo",
                'IMG = base64.decode("' + "A" * 220 + '")\n'
                'def main(config):\n    v = config.get("enabled")\n    return []\n'
                'def get_schema():\n    return schema.Schema(fields=[schema.Toggle(id="enabled", name="E", desc="D", icon="i", default=True)])\n',
                "id: demo\nfileName: demo.star\npackageName: wrongpkg\nsupports2x: true\n",
                preview2x=False,
            )
            errs = MOD.lint_app(app)
            self.assertTrue(any("packageName" in e for e in errs))
            self.assertTrue(any("@2x.webp" in e for e in errs))
            self.assertTrue(any("config.bool()" in e for e in errs))
            self.assertTrue(any("base64" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
