# Flux cross-language deep round-trip test v20
import unittest
from interop import FluxInterop

class TestFluxDeepV20(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"intent": "test", "payload": "v20_deep_consistency"}
        flux_encoded = FluxInterop.encode(data)
        decoded = FluxInterop.decode(flux_encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
