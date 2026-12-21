import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(define x 10)"
        flux_code = to_flux(code)
        lisp_code = from_flux(flux_code)
        self.assertEqual(code, lisp_code)

if __name__ == '__main__':
    unittest.main()
