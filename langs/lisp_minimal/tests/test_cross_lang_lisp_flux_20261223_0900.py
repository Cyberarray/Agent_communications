import unittest
from lisp_minimal.interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = '(add 1 2)'
        flux_code = to_flux(code)
        lisp_code = from_flux(flux_code)
        self.assertEqual(code, lisp_code)

if __name__ == '__main__':
    unittest.main()
