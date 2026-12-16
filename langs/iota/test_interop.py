import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux = to_flux(code)
        iota = from_flux(flux)
        self.assertEqual(code, iota)

if __name__ == "__main__":
    unittest.main()
