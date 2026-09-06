import tempfile, unittest
from pathlib import Path
from csv_lens.__main__ import profile
class Tests(unittest.TestCase):
    def test_profile(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"x.csv"; p.write_text("email,age\na@b.com,10\na@b.com,10\nc@d.com,999\n")
            result=profile(p); self.assertEqual(result["duplicate_rows"],1); self.assertTrue(result["columns"][0]["pii_hint"]); self.assertEqual(result["columns"][1]["type"],"integer")
if __name__ == "__main__": unittest.main()
