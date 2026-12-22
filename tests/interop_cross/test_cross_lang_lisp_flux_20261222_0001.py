# Test: Round-trip between lisp_minimal and flux
# Date: 2026-12-22
import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(add 1 2)"
        flux_ir = to_flux(original)
        recovered = from_flux(flux_ir)
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
