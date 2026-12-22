import unittest
from langs.flux.interop import to_flux, from_flux
from langs.nova.interop import to_flux as nova_to_flux, from_flux as nova_from_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        flux_data = nova_to_flux(data)
        nova_data = nova_from_flux(flux_data)
        self.assertEqual(data, nova_data)

if __name__ == '__main__':
    unittest.main()
