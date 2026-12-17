import unittest
from interop_standard import LispInteropStandard

class TestLispInteropStandard(unittest.TestCase):
    def test_roundtrip(self):
        standard = LispInteropStandard()
        code = "(+ 1 2)"
        flux = standard.to_flux(code)
        back = standard.from_flux(flux)
        self.assertEqual(code, back)

if __name__ == "__main__":
    unittest.main()
