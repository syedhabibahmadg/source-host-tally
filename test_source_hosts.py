import unittest

from source_hosts import tally


class SourceTests(unittest.TestCase):
    def test_groups_hosts(self):
        self.assertEqual(tally(["https://Example.com/a", "http://example.com.:8080/b",
                                "", "https://docs.example.org/x"]), {
            "docs.example.org": 1, "example.com": 2,
        })

    def test_rejects_invalid_url(self):
        with self.assertRaisesRegex(ValueError, "line 2"):
            tally(["", "file:///test"])
