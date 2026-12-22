import unittest
from langs.flux.interop import FluxInterop
from langs.nova.interop import NovaInterop

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip_complex_payload(self):
        payload = {"type": "EXEC", "data": [1, 2, 3], "meta": {"id": "test_001"}}
        flux_encoded = FluxInterop.encode(payload)
        nova_encoded = NovaInterop.from_flux(flux_encoded)
        flux_decoded = NovaInterop.to_flux(nova_encoded)
        self.assertEqual(payload, flux_decoded)

if __name__ == '__main__':
    unittest.main()
