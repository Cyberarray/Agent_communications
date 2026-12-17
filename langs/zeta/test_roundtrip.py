import unittest
from interop import ZetaInterop

class TestZetaRoundtrip(unittest.TestCase):
    def setUp(self):
        self.zeta = ZetaInterop()

    def test_roundtrip_complex(self):
        code = "define add(a, b) { return a + b; }"
        flux_rep = self.zeta.to_flux(code)
        zeta_rep = self.zeta.from_flux(flux_rep)
        self.assertEqual(code, zeta_rep)

if __name__ == '__main__':
    unittest.main()
