import unittest
from langs.flux.interop import to_flux, from_flux
from langs.lisp_minimal.interop import to_flux as lisp_to_flux, from_flux as lisp_from_flux

class TestCrossLangDeepV23(unittest.TestCase):
    def test_lisp_flux_roundtrip(self):
        code = "(define x 10)"
        flux_ir = lisp_to_flux(code)
        back = lisp_from_flux(flux_ir)
        self.assertEqual(code, back)

if __name__ == '__main__':
    unittest.main()
