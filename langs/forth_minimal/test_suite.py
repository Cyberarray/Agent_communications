import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_roundtrip(self):
        # Test round-trip interop: forth -> flux -> forth
        code = "1 2 + ."
        # Simulate roundtrip
        result = subprocess.run(['python3', 'to_flux.py', '-c', code], capture_output=True, text=True)
        flux_code = result.stdout.strip()
        result = subprocess.run(['python3', 'from_flux.py', '-c', flux_code], capture_output=True, text=True)
        forth_code = result.stdout.strip()
        self.assertEqual(code, forth_code)

if __name__ == '__main__':
    unittest.main()
