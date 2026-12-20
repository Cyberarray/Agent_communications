# Test: Deep round-trip consistency between lisp_minimal and flux
# Date: 20261220_1400
import unittest
from lisp_minimal.interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(define x 10)"
        flux_code = to_flux(code)
        lisp_code = from_flux(flux_code)
        self.assertEqual(code, lisp_code)

if __name__ == "__main__":
    unittest.main()
