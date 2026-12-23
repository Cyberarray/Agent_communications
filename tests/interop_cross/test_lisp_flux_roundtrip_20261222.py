import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux_repr = to_flux(code)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(code, lisp_repr)

if __name__ == "__main__":
    unittest.main()
