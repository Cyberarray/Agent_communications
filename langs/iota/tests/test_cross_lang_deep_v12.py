import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_deep_roundtrip_v12(self):
        original = {"type": "iota_op", "payload": [1, 2, 3, {"nested": "data"}]}
        flux_repr = to_flux(original)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(original, iota_repr)

if __name__ == "__main__":
    unittest.main()
