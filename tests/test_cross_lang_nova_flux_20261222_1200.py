import unittest
from langs.nova.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        nova_code = "(define x 10)"
        flux_rep = to_flux(nova_code)
        nova_back = from_flux(flux_rep)
        self.assertEqual(nova_code, nova_back)

if __name__ == '__main__':
    unittest.main()
