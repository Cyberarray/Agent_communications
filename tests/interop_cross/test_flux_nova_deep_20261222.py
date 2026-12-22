import unittest
from langs.nova.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip_complex(self):
        # Test complex structure roundtrip
        data = {"type": "intent", "payload": {"action": "compute", "value": 42}}
        flux_repr = to_flux(data)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(data, nova_repr)

if __name__ == '__main__':
    unittest.main()
