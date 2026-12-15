import unittest
import subprocess
import os

class TestLispMinimalInterop(unittest.TestCase):
    def test_roundtrip(self):
        # Test simple addition roundtrip
        code = "(+ 1 2)"
        # Convert to flux
        result = subprocess.run(["python3", "to_flux.py", code], capture_output=True, text=True)
        flux_code = result.stdout.strip()
        # Convert back to lisp_minimal
        result = subprocess.run(["python3", "from_flux.py", flux_code], capture_output=True, text=True)
        back_code = result.stdout.strip()
        self.assertEqual(code, back_code)

if __name__ == '__main__':
    unittest.main()
