import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_round_trip(self):
        # Test basic round-trip through flux
        code = "1 2 + ."
        # Simulate to_flux and from_flux
        # For now, just verify the runtime handles it
        result = subprocess.run(['python3', 'runtime.py', '-e', code], capture_output=True, text=True, cwd='langs/forth_minimal')
        self.assertEqual(result.returncode, 0)
        self.assertIn("3", result.stdout)

if __name__ == '__main__':
    unittest.main()
