import unittest
from langs.flux.interop import to_flux, from_flux
from langs.nova.interop import to_flux as nova_to_flux, from_flux as nova_from_flux

class TestFluxNovaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "hello_nova"}
        flux_repr = nova_to_flux(data)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(data, nova_repr)

if __name__ == '__main__':
    unittest.main()
