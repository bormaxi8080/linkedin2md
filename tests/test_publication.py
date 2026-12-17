from pathlib import Path
import unittest

from tools.check_publication import ARTWORK, unsafe


class PublicationTests(unittest.TestCase):
    def test_reviewed_artwork_only(self):
        root = Path(__file__).resolve().parents[1]
        for path in ARTWORK:
            data = (root / path).read_bytes()
            self.assertEqual(data[8:12], b"WEBP")
            self.assertIn(data[12:16], (b"VP8 ", b"VP8L"))
            self.assertEqual(len(data), 20 + int.from_bytes(data[16:20], "little") + (data[16] & 1))
            self.assertFalse(unsafe(path, data))
            self.assertTrue(unsafe(path, data + b"x"))
            self.assertTrue(unsafe("assets/promo/copy.webp", data))
            self.assertTrue(unsafe(path, b"replacement"))

    def test_private_content(self):
        for data in (b"contact@" + b"domain.invalid", b"+1 " + b"202 " + b"555 0199",
                     b"https://linkedin.com/" + b"in/sample", b"BEGIN:" + b"VCARD",
                     b"ghp_" + b"x" * 30, b"\0", b"\xff"):
            self.assertTrue(unsafe("note.md", data))

    def test_private_paths(self):
        for path in ("backup/test", ".env.secret", "a.vcf", "x.pdf", "notes/input/x"):
            self.assertTrue(unsafe(path, b""))
        self.assertTrue(unsafe("sample.json", b'{"basics": {}}'))

    def test_documentation(self):
        self.assertFalse(unsafe("doc.md", b"alex@example.com"))
