"""Synthetic tests for the local watch. No access to personal files."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import presidio as m


class Watch(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.data = {"guide": b"original"}
        self.missing = []
        self.seal = self.root / "sigillo.json"
        self.report = self.root / "presidio.json"
        self.original = json.dumps({"file": {"guide": hashlib.sha256(b"original").hexdigest()}, "progetti": []})
        self.seal.write_bytes(self.original.encode())
        self.code = m.custodia.codice(self.original)
        self.mock(m.custodia, "raccogli", return_value=(self.data, self.missing))
        self.mock(m, "defender", return_value="on")
        self.photo = self.mock(m.sorveglia, "main", return_value=0)
        self.clock = self.mock(m.time, "time", return_value=100000)
        self.mock("builtins", "print")

    def mock(self, owner, key, **kwargs):
        p = patch(owner + "." + key, **kwargs) if isinstance(owner, str) else patch.object(owner, key, **kwargs)
        self.addCleanup(p.stop)
        return p.start()

    def run_check(self, expected, remember=False, apps=False):
        self.assertEqual(m.check(self.root, self.code, "en", remember, apps), expected)
        return json.loads(self.report.read_bytes())

    def test_same_total_new_content(self):
        self.data["guide"] = b"reviewed text"
        self.run_check(1)
        self.assertFalse(self.run_check(1, True)["outside_review"])
        self.data["guide"] = b"another change"
        self.assertEqual(self.run_check(1)["outside_review"], ["guide"])
        self.assertEqual(self.seal.read_bytes(), self.original.encode())

    def test_old_risk_and_no_secret_values_in_report(self):
        raw = b"TOKEN=" + b"example000012345"
        changes, fresh, hints = m.compare({"x": hashlib.sha256(raw).hexdigest()}, {"x": raw}, [], {})
        self.assertEqual((changes, fresh, hints), ({}, [], ["x"]))
        self.data["guide"] = raw
        self.run_check(1)
        self.assertNotIn(raw, self.report.read_bytes())

    def test_partial_and_missing(self):
        self.data.clear()
        self.missing.append("guide")
        self.assertIn("guide", self.run_check(2)["unreadable"])
        self.assertEqual(m.check(self.root, self.code, "it", True, False), 2)
        self.missing.clear()
        self.assertEqual(self.run_check(1)["outside_review"], ["guide"])
        self.assertEqual(m.check(self.root, self.code, "it", True, False), 2)

    def test_changed_during_review(self):
        self.run_check(0)
        self.data["guide"] = b"later"
        self.assertEqual(m.check(self.root, self.code, "it", True, False), 2)
        self.assertFalse(self.photo.called)

    def test_changed_reference_stops_before_reading(self):
        self.seal.write_bytes(self.original.encode() + b" ")
        with self.assertRaises(ValueError):
            m.check(self.root, self.code, "en", False, False)
        m.custodia.raccogli.assert_not_called()

    def test_apps_speed_up_then_return(self):
        self.run_check(0, apps=True)
        self.clock.return_value += 300
        self.data["guide"] = b"event"
        self.run_check(1, apps=True)
        self.assertEqual(self.photo.call_count, 1)
        self.clock.return_value += 600
        self.run_check(1, apps=True)
        self.assertEqual(self.photo.call_count, 2)
        self.data["guide"] = b"original"
        self.clock.return_value += 4000
        self.run_check(0, apps=True)
        self.assertEqual(self.photo.call_count, 2)

    def test_windows_status_unknown(self):
        self.mock(m, "defender", return_value="unknown")
        self.run_check(2)


if __name__ == "__main__":
    unittest.main()
