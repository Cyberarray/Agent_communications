import unittest
import subprocess
import os

class TestForthMinimal(unittest.TestCase):
    def test_execution(self):
        # Simple Forth program: 1 2 +
        # Assuming run.py takes input from stdin or file
        result = subprocess.run(['python3', 'run.py', '-e', '1 2 +'], capture_output=True, text=True)
        self.assertEqual(result.stdout.strip(), '3')

if __name__ == '__main__':
    unittest.main()
