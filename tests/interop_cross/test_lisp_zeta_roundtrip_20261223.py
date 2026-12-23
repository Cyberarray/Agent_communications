import unittest
from langs.lisp_minimal.to_flux import to_flux as lisp_to_flux
from langs.lisp_minimal.from_flux import from_flux as flux_to_lisp
from langs.zeta.to_flux import to_flux as zeta_to_flux
from langs.zeta.from_flux import from_flux as flux_to_zeta

class TestLispZetaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux = lisp_to_flux(code)
        zeta_code = flux_to_zeta(flux)
        flux_back = zeta_to_flux(zeta_code)
        lisp_back = flux_to_lisp(flux_back)
        self.assertEqual(code, lisp_back)

if __name__ == '__main__':
    unittest.main()
