import unittest
from langs.nova.interop import to_flux, from_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip_complex(self):
        original = {"type": "intent", "payload": "compute_pi", "depth": 10}
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == "__main__":
    unittest.main()
