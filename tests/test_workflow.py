import importlib.util
import json
import os
import time
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.source = self.work / "workspace/input"
        self.output = self.work / "workspace/output"
        self.backup = self.work / "workspace/backup"
        shutil.copytree(ROOT / "examples/input", self.source)

    def cli(self, *args, fails=False):
        result = subprocess.run([sys.executable, "-B", str(ROOT / "linkedin2md.py"), *args],
                                cwd=self.work, capture_output=True, text=True)
        self.assertEqual(result.returncode != 0, fails, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_dry_run(self):
        before = snapshot(self.work)
        self.assertIn("3 profiles", self.cli("convert", "--dry-run"))
        self.assertEqual(before, snapshot(self.work))
        self.assertFalse(self.output.exists())
        self.assertFalse(self.backup.exists())

    def test_example_reproducible(self):
        before = snapshot(self.source)
        self.cli("convert")
        self.assertEqual(before, snapshot(self.source))
        self.assertEqual(snapshot(self.output), snapshot(ROOT / "examples/output"))
        self.cli("index")
        self.assertEqual(snapshot(self.output), snapshot(ROOT / "examples/output"))
        self.assertIn("Вера", (self.output / "profiles.md").read_text(encoding="utf-8"))
        self.assertEqual(len(snapshot(self.backup)), 4)

    def test_notes_and_ids_survive(self):
        self.cli("convert")
        folder = self.output / "resume/Vera Demo"
        notes = folder / "notes.md"
        card = folder / "Vera Demo.summary.md"
        original = card.read_bytes()
        notes.write_text("my notes")
        card.write_bytes(original + b"custom field")
        self.cli("convert")
        self.assertTrue(card.read_bytes().endswith(b"custom field"))
        self.cli("convert", "--regenerate")
        self.assertEqual(notes.read_text(), "my notes")
        self.assertEqual(original, card.read_bytes())
        self.assertIn(original + b"custom field", snapshot(self.backup).values())

    def test_invalid_document_stops_batch(self):
        (self.source / "z.json").write_text('{"basics":{}}')
        self.cli("convert", fails=True)
        self.assertFalse(self.output.exists())
        (self.source / "z.json").write_text("invalid")
        self.cli("convert", fails=True)
        self.assertFalse(self.output.exists())

    def test_bad_index_input_preserves_index(self):
        self.cli("convert")
        index = self.output / "profiles.md"
        before = index.read_bytes()
        next(self.output.rglob("*.json")).write_text("{")
        self.cli("index", fails=True)
        self.assertEqual(before, index.read_bytes())

    def test_overlap_and_unrelated_output(self):
        self.cli("convert", "--backup", self.source, fails=True)
        self.cli("convert", "--output", self.source / "nested", fails=True)
        self.output.mkdir()
        marker = self.output / "private.txt"
        marker.write_text("keep")
        self.cli("convert", fails=True)
        self.assertEqual(marker.read_text(), "keep")

    def test_reject_symlinks(self):
        (self.source / "Alias.json").symlink_to(self.source / "Alex_Example.resume.json")
        self.cli("convert", fails=True)
        self.assertFalse(self.output.exists())

    def test_reduced(self):
        self.cli("convert", "--no-contacts")
        self.assertFalse(list(self.output.rglob("*.vcf")))
        self.assertNotIn(b"alex@example.com", b"".join(snapshot(self.output).values()))
        self.assertFalse(self.backup.exists())
        self.cli("convert", "--no-contacts", "--with-backup")
        self.assertIn(b"alex@example.com", b"".join(snapshot(self.backup).values()))
        self.cli("convert", "--redact", fails=True)

    def test_redact(self):
        self.cli("convert", "--redact")
        content = b"".join(snapshot(self.output).values())
        for value in (b"Alex", b"Example", b"example.com", b"Research analyst"):
            self.assertNotIn(value, content)
        self.assertEqual(len(list(self.output.rglob("*.json"))), 3)
        self.cli("convert", fails=True)

    def test_strict_random_and_silent(self):
        self.assertEqual(self.cli("convert", "--strict-privacy"), "")
        second = self.work / "alternate"
        self.cli("convert", "--redact", "--output", second)
        self.assertFalse(self.backup.exists())
        self.assertTrue(set(snapshot(second)).isdisjoint(p for p in snapshot(self.output)
                                                         if p.parts[0] == "resume"))
        self.cli("convert", "--strict-privacy", "--with-backup", fails=True)
        self.cli("convert", "--redact", fails=True)

    def test_private_key(self):
        key = self.work / "secret.key"
        key.write_bytes(os.urandom(32))
        key.chmod(0o600)
        self.cli("convert", "--redact", "--alias-key", key)
        before = snapshot(self.output)
        self.cli("convert", "--redact", "--alias-key", key)
        self.assertEqual(before, snapshot(self.output))
        key.write_bytes(os.urandom(32))
        self.cli("convert", "--redact", "--alias-key", key, fails=True)
        self.assertEqual(before, snapshot(self.output))
        self.assertFalse(self.backup.exists())

    def test_expiry_is_opt_in(self):
        self.cli("convert")
        target = next(self.backup.rglob("*.json"))
        when = time.time() - 10 * 86400
        os.utime(target, (when, when))
        unknown = target.parent / "unrelated"
        unknown.write_text("keep")
        os.utime(unknown, (when, when))
        args = ("prune-backups", "--backup-dir", self.backup, "--backup-retention-days", "5")
        self.assertIn("1 verified", self.cli(*args))
        self.assertTrue(target.exists())
        self.cli(*args, "--apply")
        self.assertFalse(target.exists())
        self.assertTrue(unknown.exists())

    def test_omit_copies(self):
        self.cli("convert", "--no-backup", "--no-attachments")
        self.assertFalse(self.backup.exists())
        self.assertFalse(list(self.output.rglob("*.vcf")))
        self.cli("convert", "--no-backup", "--regenerate", fails=True)

    def test_no_contact_values_in_index(self):
        self.cli("convert")
        self.assertNotIn("@", (self.output / "profiles.md").read_text(encoding="utf-8"))

    def test_invalid_attachment(self):
        (self.source / "Missing.pdf").write_bytes(b"fixture")
        self.cli("convert", fails=True)
        self.assertFalse(self.backup.exists())

    def test_originals_and_blank_fields(self):
        (self.source / "Alex_Example.pdf").write_bytes(b"fixture")
        (self.source / "Alex_Example.jpg").write_bytes(b"image")
        (self.source / "Field Test.json").write_text(json.dumps(
            {"basics": {"name": "Sample", "label": None, "email": "", "phone": None}}))
        self.cli("convert")
        self.assertEqual(next(self.output.rglob("*.original.pdf")).read_bytes(), b"fixture")
        self.assertEqual(next(self.output.rglob("*.jpg")).read_bytes(), b"image")
        self.assertEqual(next(self.output.rglob("Field Test.md")).read_text().strip(), "# Sample")

    def test_legacy_wrappers(self):
        for command in (["update.sh", self.source, self.output, self.backup, "1"],
                        ["build.sh", self.output]):
            subprocess.run(["bash", ROOT / command[0], *command[1:]], cwd=self.work,
                           check=True, stdout=subprocess.PIPE)
        self.assertEqual(snapshot(self.output), snapshot(ROOT / "examples/output"))

    @unittest.skipUnless(importlib.util.find_spec("fpdf"), "PDF support is optional")
    def test_pdf(self):
        self.cli("doctor", "--pdf")
        self.cli("convert", "--pdf")
        files = list(self.output.rglob("*.pdf"))
        self.assertEqual(len(files), 3)
        for file in files:
            self.assertTrue(file.read_bytes().startswith(b"%PDF-"))

    @unittest.skipUnless(importlib.util.find_spec("fpdf"), "PDF support is optional")
    def test_pdf_does_not_load_image_math(self):
        photo = self.source / "Alex_Example.jpg"
        photo.write_bytes(b"opaque attachment")
        # Start a fresh interpreter so an earlier test cannot mask a module import.
        probe = """
import runpy, sys
sys.path.insert(0, sys.argv.pop(1))
sys.argv[0] = "linkedin2md"
runpy.run_module("linkedin2md", run_name="__main__")
for module in ("PIL.ImageMath", "PIL._imagingmath"):
    if module in sys.modules:
        raise AssertionError(module)
"""
        subprocess.run([sys.executable, "-B", "-c", probe, str(ROOT), "convert", "--pdf"],
                       cwd=self.work, check=True, stdout=subprocess.PIPE)
        folder = self.output / "resume/Alex_Example"
        self.assertEqual((folder / photo.name).read_bytes(), photo.read_bytes())
        self.assertTrue((folder / "Alex_Example.pdf").read_bytes().startswith(b"%PDF-"))

    def test_font_failure_preserves_input(self):
        before = snapshot(self.source)
        self.cli("convert", "--pdf", "--font", self.work / "missing.ttf", fails=True)
        self.assertEqual(before, snapshot(self.source))
        self.assertFalse((self.output / "profiles.md").exists())

    def test_version(self):
        version = (ROOT / "VERSION").read_text().strip()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertEqual(version, self.cli("--version").strip())
        log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual(re.search(r"^## \[([^\]]+)\]", log, re.M).group(1), version)


class PublishedFiles(unittest.TestCase):
    def test_links(self):
        tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
        for name in tracked:
            if not name.endswith(".md"):
                continue
            path = ROOT / name
            for link in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                target = (path.parent / unquote(link.split("#")[0])).resolve()
                relative = target.relative_to(ROOT).as_posix()
                self.assertTrue(relative in tracked or any(p.startswith(relative + "/") for p in tracked),
                                name + ": " + link)

    def test_no_private_directories(self):
        tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
        for path in tracked:
            self.assertFalse(path.startswith(("input/", "output/", "backup/", "workspace/", "images/", "icons/")), path)
            if path.lower().endswith((".vcf", ".resume.json", ".pdf", ".jpeg", ".jpg")):
                self.assertTrue(path.startswith("examples/"), path)
                for address in re.findall(rb"[\w.+-]+@[\w.-]+\.\w+", (ROOT / path).read_bytes()):
                    self.assertTrue(address.lower().endswith(b"@example.com"), path)
