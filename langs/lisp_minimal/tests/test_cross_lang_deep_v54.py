# Cross-language round-trip test v54: Lisp <-> Flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "expression", "value": "(+ 1 2 3)"}
        flux_repr = to_flux(data)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
