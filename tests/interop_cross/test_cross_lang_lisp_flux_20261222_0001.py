# Test: Round-trip lisp_minimal <-> flux
# Date: 2026-12-22
import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux_code = to_flux(code)
        back_to_lisp = from_flux(flux_code)
        self.assertEqual(code, back_to_lisp)

if __name__ == "__main__":
    unittest.main()
