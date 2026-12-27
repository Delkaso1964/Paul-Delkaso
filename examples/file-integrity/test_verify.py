import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name('verify.py')

class IntegrityTests(unittest.TestCase):
    def test_matching_and_changed_files(self):
        with tempfile.TemporaryDirectory() as folder:
            a = Path(folder) / 'a.txt'
            b = Path(folder) / 'b.txt'
            a.write_bytes(b'Example record')
            b.write_bytes(b'Example record')
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), str(a), str(b)], capture_output=True).returncode, 0)
            b.write_bytes(b'Changed record')
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), str(a), str(b)], capture_output=True).returncode, 1)
            b.unlink()
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), str(a), str(b)], capture_output=True).returncode, 2)

if __name__ == '__main__':
    unittest.main()
