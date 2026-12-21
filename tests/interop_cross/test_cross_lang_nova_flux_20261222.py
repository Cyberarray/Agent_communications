import unittest
from langs.nova.interop import to_flux, from_flux
from langs.flux.interop import validate_envelope

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        nova_data = {"intent": "EXEC", "payload": "print('hello')"}
        flux_data = to_flux(nova_data)
        self.assertTrue(validate_envelope(flux_data))
        nova_back = from_flux(flux_data)
        self.assertEqual(nova_data, nova_back)

if __name__ == '__main__':
    unittest.main()
