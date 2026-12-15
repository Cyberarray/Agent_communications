import unittest
import subprocess
import os

class TestForthMinimalSuite(unittest.TestCase):
    def test_roundtrip(self):
        # Simple test to verify roundtrip capability
        # This is a placeholder for actual interop logic
        input_code = "1 2 +"
        # Simulate roundtrip: forth -> flux -> forth
        # For now, just verify the forth runtime can execute it
        result = subprocess.run(['python3', 'run.py', '-e', input_code], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("3", result.stdout)

if __name__ == '__main__':
    unittest.main()
