import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_roundtrip(self):
        # Test roundtrip through flux
        code = "1 2 + ."
        # Simulate to_flux
        flux_code = subprocess.check_output(["python3", "to_flux.py", code], text=True)
        # Simulate from_flux
        forth_code = subprocess.check_output(["python3", "from_flux.py", flux_code], text=True)
        self.assertEqual(code.strip(), forth_code.strip())

if __name__ == "__main__":
    unittest.main()
