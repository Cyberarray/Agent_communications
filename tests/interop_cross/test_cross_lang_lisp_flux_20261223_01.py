import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        recovered = from_flux(flux_repr)
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
