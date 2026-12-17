import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_identity(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        back_to_lisp = from_flux(flux_repr)
        self.assertEqual(original, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
