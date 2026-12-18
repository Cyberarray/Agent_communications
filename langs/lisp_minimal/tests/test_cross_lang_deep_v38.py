# Test for cross-language round-trip consistency (Lisp -> Flux -> Lisp)
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v38(self):
        code = "(define x 10)"
        flux_ir = to_flux(code)
        back_to_lisp = from_flux(flux_ir)
        self.assertEqual(code, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
