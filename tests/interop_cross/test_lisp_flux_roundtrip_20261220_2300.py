import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        lisp_code = "(add 1 2)"
        flux_code = to_flux(lisp_code)
        roundtrip_lisp = from_flux(flux_code)
        self.assertEqual(lisp_code, roundtrip_lisp)

if __name__ == '__main__':
    unittest.main()
