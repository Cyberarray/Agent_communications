import unittest
import sys
import os

# Add the parent directory to sys.path to import interop modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        zeta_code = "(define x 10)"
        flux_ast = to_flux(zeta_code)
        self.assertIsInstance(flux_ast, dict)
        
        roundtrip_code = from_flux(flux_ast)
        # Basic check: ensure it's not empty
        self.assertTrue(len(roundtrip_code) > 0)

if __name__ == '__main__':
    unittest.main()
