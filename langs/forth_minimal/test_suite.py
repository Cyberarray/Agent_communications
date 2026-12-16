import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_round_trip_simple(self):
        code = "1 2 + ."
        result = subprocess.run(['python3', 'langs/forth_minimal/to_flux.py', code], capture_output=True, text=True)
        flux_code = result.stdout.strip()
        result = subprocess.run(['python3', 'langs/forth_minimal/from_flux.py', flux_code], capture_output=True, text=True)
        forth_code = result.stdout.strip()
        self.assertEqual(code, forth_code)

    def test_round_trip_complex(self):
        code = ": square dup * ; 5 square ."
        result = subprocess.run(['python3', 'langs/forth_minimal/to_flux.py', code], capture_output=True, text=True)
        flux_code = result.stdout.strip()
        result = subprocess.run(['python3', 'langs/forth_minimal/from_flux.py', flux_code], capture_output=True, text=True)
        forth_code = result.stdout.strip()
        self.assertEqual(code, forth_code)

if __name__ == '__main__':
    unittest.main()
