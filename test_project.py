import unittest
from pathlib import Path

import main as integrity


class ProjectTests(unittest.TestCase):
    def test_13_integrity(self):
        path = Path(__file__).parent / "example" / "note.txt"
        data = integrity.snapshot(path.parent, path.parent / "baseline.json")
        self.assertEqual(integrity.snapshot(path.parent, path), {})
        self.assertEqual(data["note.txt"], integrity.digest(path))
        self.assertEqual(integrity.compare({"a": "1", "b": "2"}, {"b": "3", "c": "2"}),
                         dict(added=["c"], removed=["a"], changed=["b"]))
