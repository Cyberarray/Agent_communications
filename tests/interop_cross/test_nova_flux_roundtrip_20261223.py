import unittest
from langs.nova.to_flux import to_flux
from langs.nova.from_flux import from_flux

class TestNovaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        nova_code = "(define x 10)"
        flux_code = to_flux(nova_code)
        nova_back = from_flux(flux_code)
        self.assertEqual(nova_code, nova_back)

if __name__ == '__main__':
    unittest.main()
