# Test for cross-language deep round-trip consistency (v110)
import unittest
from flux.interop import FluxInterop

class TestFluxDeepInteropV110(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"intent": "EXECUTE", "payload": "flux_v110_test_payload"}
        interop = FluxInterop()
        serialized = interop.serialize(data)
        deserialized = interop.deserialize(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
