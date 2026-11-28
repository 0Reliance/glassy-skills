import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.check_public_surface import REQUIRED_DOCS, check_public_surface


def minimal_surface(root: Path, *, alt="A useful example", token="", include_image=True):
    readme = "# Test\n\nPreview library with 2 workflows.\n"
    if include_image:
        readme += f"\n![{alt}](assets/showcase/example.webp)\n"
    readme += token
    (root / "README.md").write_text(readme)
    (root / "START-HERE.md").write_text("# Start\n")
    (root / "INDEX.md").write_text("# Workflow library\n")
    (root / "CONTRIBUTING.md").write_text("# Contributing\n")
    (root / "LICENSE").write_text("Preview.\n")
    (root / "docs").mkdir()
    for rel in REQUIRED_DOCS:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            continue
        path.write_text("# Guide\n")
    assets = root / "assets" / "showcase"
    assets.mkdir(parents=True)
    image = assets / "example.webp"
    image.write_bytes(b"owned image")
    image2 = assets / "two.webp"
    image2.write_bytes(b"owned image two")
    image3 = assets / "three.webp"
    image3.write_bytes(b"owned image three")
    manifest = {
        "provenance": "Project-owned test images",
        "rights": "Test only",
        "assets": [
            {"file": "assets/showcase/example.webp", "sha256": hashlib.sha256(image.read_bytes()).hexdigest()},
            {"file": "assets/showcase/two.webp", "sha256": hashlib.sha256(image2.read_bytes()).hexdigest()},
            {"file": "assets/showcase/three.webp", "sha256": hashlib.sha256(image3.read_bytes()).hexdigest()},
        ],
    }
    (root / "assets" / "MANIFEST.json").write_text(json.dumps(manifest))
    (root / "assets" / "README.md").write_text("# Media\n")
    (root / "catalog.json").write_text(json.dumps({"card_count": 2}))


class PublicSurfaceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_surface_passes(self):
        minimal_surface(self.root)
        self.assertEqual(check_public_surface(self.root), [])

    def test_empty_alt_fails(self):
        minimal_surface(self.root, alt="")
        self.assertTrue(any("alt" in e for e in check_public_surface(self.root)))

    def test_internal_token_fails(self):
        minimal_surface(self.root, token="\nlocalhost\n")
        self.assertTrue(any("internal token" in e for e in check_public_surface(self.root)))

    def test_forbidden_voice_fails(self):
        minimal_surface(self.root, token="\nrevolutionary\n")
        self.assertTrue(any("marketing token" in e for e in check_public_surface(self.root)))

    def test_missing_image_fails(self):
        minimal_surface(self.root)
        (self.root / "assets" / "showcase" / "example.webp").unlink()
        self.assertTrue(any("image missing" in e for e in check_public_surface(self.root)))

    def test_missing_provenance_fails(self):
        minimal_surface(self.root)
        manifest = json.loads((self.root / "assets" / "MANIFEST.json").read_text())
        manifest["assets"] = manifest["assets"][1:]
        (self.root / "assets" / "MANIFEST.json").write_text(json.dumps(manifest))
        self.assertTrue(any("lacks manifest provenance" in e for e in check_public_surface(self.root)))


if __name__ == "__main__":
    unittest.main()
