import tempfile
import unittest
from pathlib import Path
import csv

from review import SAMPLES, intervals, export


class TestReview(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(list(intervals([])), [])

    def test_no_hit(self):
        self.assertEqual(list(intervals([0, 0, 0])), [])

    def test_boundary(self):
        self.assertEqual(list(intervals([1, 0, 2, 1])), [(0, 0, 1, 1), (2, 3, 2, 3)])

    def test_bad_counts(self):
        for n in (-1, 1.5, "1", None, True):
            with self.subTest(count=n), self.assertRaises(ValueError):
                list(intervals([n]))

    def test_sparse(self):
        rows = list(intervals(SAMPLES['sparse']))
        self.assertEqual((len(rows), sum(r[2] for r in rows)), (20, 47))
        self.assertEqual(rows[0], (16, 18, 3, 3))

    def test_dense(self):
        self.assertEqual(list(intervals(SAMPLES['dense'])), [(0, 61, 62, 1638)])

    def test_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            export("demo", [0, 1, 2, 0, 1], Path(folder))
            with (Path(folder) / "demo.csv").open(encoding="utf-8-sig", newline="") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[1:], [["1","2","2","3"], ["4","4","1","1"]])


if __name__ == "__main__":
    unittest.main()
