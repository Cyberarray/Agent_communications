# Test for cross-language deep round-trip consistency
import unittest
from flux.interop import FluxInterop

class TestFluxDeepInterop(unittest.TestCase):
    def test_roundtrip_v16(self):
        data = {"intent": "test", "payload": "deep_v16_consistency"}
        flux_data = FluxInterop.to_flux(data)
        back = FluxInterop.from_flux(flux_data)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
