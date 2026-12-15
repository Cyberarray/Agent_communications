import unittest
from runtime import ForthRuntime
from to_flux import to_flux
from from_flux import from_flux

class TestForthInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "10 20 +"
        flux_repr = to_flux(code)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(code, forth_repr)

if __name__ == '__main__':
    unittest.main()
