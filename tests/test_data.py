import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import server

class DataHandlingTests(unittest.TestCase):
    def test_normalizes_case_and_deduplicates_exact_retry(self):
        rows = server.load_rows()
        payments = [r for r in rows if r["service"] == "payments-api" and r["date"] == "2026-10-12"]
        self.assertEqual(len(payments), 1)
        self.assertTrue(all(r["service"] == r["service"].lower() for r in rows))

    def test_keeps_missing_and_invalid_values_for_transparent_ui_handling(self):
        rows = server.load_rows()
        self.assertTrue(any(r.get("p95_ms") is None for r in rows))
        self.assertTrue(any(r.get("cost_usd", 0) < 0 for r in rows))

if __name__ == "__main__": unittest.main()
