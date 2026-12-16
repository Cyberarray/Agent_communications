import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux = to_flux(code)
        back = from_flux(flux)
        self.assertEqual(code, back)

if __name__ == '__main__':
    unittest.main()
