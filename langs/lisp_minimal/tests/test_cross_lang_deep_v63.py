# Cross-language round-trip test v63: Lisp -> Flux -> Lisp
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = "(define x 10)"
        flux_repr = to_flux(data)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
