import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTripV16(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "iota_node", "payload": [1, 2, {"nested": "value"}], "meta": "v16"}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == "__main__":
    unittest.main()
