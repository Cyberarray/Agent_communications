import unittest
from langs.lisp_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v99(self):
        code = "(define x 10)"
        flux_ir = to_flux(code)
        roundtrip = from_flux(flux_ir)
        self.assertEqual(code, roundtrip)

if __name__ == '__main__':
    unittest.main()
