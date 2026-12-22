# Test: Roundtrip Lisp <-> Flux
# Purpose: Deepen interop testing
import unittest
from langs.lisp_minimal.interop import to_flux, from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = "(add 1 2)"
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
