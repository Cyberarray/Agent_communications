import unittest
import subprocess
import json

class TestLispMinimalInterop(unittest.TestCase):
    def test_roundtrip(self):
        # Simple Lisp expression
        original = "(add 1 2)"
        
        # Convert to flux
        process = subprocess.Popen(['python3', 'to_flux.py', original], stdout=subprocess.PIPE, text=True)
        flux_code = process.stdout.read().strip()
        
        # Convert back to lisp
        process = subprocess.Popen(['python3', 'from_flux.py', flux_code], stdout=subprocess.PIPE, text=True)
        lisp_code = process.stdout.read().strip()
        
        self.assertEqual(original, lisp_code)

if __name__ == '__main__':
    unittest.main()
