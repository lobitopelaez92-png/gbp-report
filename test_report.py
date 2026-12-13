import unittest
from report import *

class Tests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text())
        self.points = self.data["multiDailyMetricTimeSeries"][0]["dailyMetricTimeSeries"][0]["timeSeries"]["datedValues"]

    def test_duplicate(self):
        self.points.append(self.points[0])
        self.assertRaises(ValueError, extract, self.data)

    def test_missing(self):
        self.points.pop()
        self.assertIn("29/30", render(self.data, "", "2026-11"))

    def test_escape(self):
        self.assertNotIn("<script>", render(self.data, "<script>", "2026-11"))

    def test_period(self):
        self.assertRaises(ValueError, render, self.data, "", "2026-10")

    def test_sum(self):
        self.points[:] = self.points[:2]
        self.points[0].pop("value")
        self.points[1]["value"] = "97"
        self.assertIn("<h2>97</h2>", render(self.data, "", "2026-11"))
