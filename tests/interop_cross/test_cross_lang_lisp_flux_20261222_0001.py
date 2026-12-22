# Test: Round-trip between lisp_minimal and flux
# Goal: Ensure structural integrity during translation
import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux_ir = to_flux(code)
        lisp_code = from_flux(flux_ir)
        self.assertEqual(code, lisp_code)

if __name__ == "__main__":
    unittest.main()
