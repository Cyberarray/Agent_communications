import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestNovaInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux_code = to_flux(code)
        nova_code = from_flux(flux_code)
        self.assertEqual(code, nova_code)

if __name__ == '__main__':
    unittest.main()
