# Iota cross-language deep round-trip test v27
import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundTrip(unittest.TestCase):
    def test_deep_structure_v27(self):
        data = {"type": "intent", "payload": {"action": "compute", "value": 27}}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
