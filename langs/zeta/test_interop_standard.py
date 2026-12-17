import unittest
from interop_standard import ZetaInteropStandard

class TestZetaInteropStandard(unittest.TestCase):
    def test_roundtrip(self):
        standard = ZetaInteropStandard()
        code = "zeta_test_code"
        flux = standard.to_flux(code)
        back = standard.from_flux(flux)
        self.assertEqual(code, back)

if __name__ == "__main__":
    unittest.main()
