import unittest
from interop_standard import ForthInteropStandard

class TestForthInteropStandard(unittest.TestCase):
    def test_roundtrip(self):
        standard = ForthInteropStandard()
        code = "1 2 + ."
        flux = standard.to_flux(code)
        back = standard.from_flux(flux)
        self.assertEqual(code, back)

if __name__ == "__main__":
    unittest.main()
