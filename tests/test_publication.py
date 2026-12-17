import unittest

from tools.check_publication import unsafe


class PublicationTests(unittest.TestCase):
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
