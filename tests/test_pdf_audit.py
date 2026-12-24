from datetime import date
import unittest
from unittest.mock import patch

from tools import audit_pdf as audit


class PillowReview(unittest.TestCase):
    def setUp(self):
        self.issue = {"id": "GHSA-rr9w-vmjp-9cg9", "fixed_in": []}
        self.args = ["Pillow", "13.0.0", [self.issue], date(2026, 12, 24)]
        mock = patch.object(audit, "metadata")
        self.latest = mock.start()
        self.addCleanup(mock.stop)
        self.latest.return_value = {"info": {"name": "Pillow", "version": "13.0.0"}}

    def test_review_is_scoped(self):
        for index, value in [(0, "fpdf2"), (1, "13.0.1"), (2, [{"id": "other"}]),
                             (2, [self.issue, {"id": "other"}]),
                             (2, [dict(self.issue, fixed_in=["13.0.1"])]),
                             (3, date(2027, 1, 23))]:
            with self.subTest(value=value):
                args = self.args.copy()
                args[index] = value
                self.assertFalse(audit.reviewed_pillow(*args))
        self.latest.assert_not_called()

    def test_changed_file_or_new_release_blocks(self):
        with patch.dict(audit.REVIEWED, {"pdf_export.py": "changed"}):
            self.assertFalse(audit.reviewed_pillow(*self.args))
        self.latest.assert_not_called()
        self.assertTrue(audit.reviewed_pillow(*self.args))
        self.latest.return_value["info"]["version"] = "13.0.1"
        self.assertFalse(audit.reviewed_pillow(*self.args))
