# Test for lisp_minimal to flux round-trip consistency
import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        lisp_code = "(add 1 2)"
        flux_code = to_flux(lisp_code)
        back_to_lisp = from_flux(flux_code)
        self.assertEqual(lisp_code, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
