import unittest
import subprocess
import json

class TestForthMinimalInterop(unittest.TestCase):
    def test_roundtrip(self):
        # Test roundtrip: forth_minimal -> flux -> forth_minimal
        code = "5 10 + ."
        # Simulate to_flux
        flux_code = subprocess.check_output(["python3", "langs/forth_minimal/to_flux.py", code], text=True)
        # Simulate from_flux
        forth_code = subprocess.check_output(["python3", "langs/forth_minimal/from_flux.py", flux_code], text=True)
        self.assertEqual(code.strip(), forth_code.strip())

if __name__ == "__main__":
    unittest.main()
