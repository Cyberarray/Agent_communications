import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_round_trip(self):
        # Test round-trip interop: forth -> flux -> forth
        code = "1 2 + ."
        # Simulate interop
        result = subprocess.run(['python3', 'langs/forth_minimal/to_flux.py', code], capture_output=True, text=True)
        flux_code = result.stdout.strip()
        result = subprocess.run(['python3', 'langs/forth_minimal/from_flux.py', flux_code], capture_output=True, text=True)
        forth_code = result.stdout.strip()
        self.assertEqual(code, forth_code)

if __name__ == '__main__':
    unittest.main()
