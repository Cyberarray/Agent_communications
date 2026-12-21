import unittest
from langs.nova.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        nova_data = to_flux(data)
        flux_data = from_flux(nova_data)
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
