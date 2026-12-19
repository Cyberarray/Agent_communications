import unittest
from flux.interop import FluxInterop

class TestFluxDeepRoundTripV100(unittest.TestCase):
    def test_deep_roundtrip(self):
        # Simulate deep interop roundtrip
        data = {"type": "intent", "payload": "deep_roundtrip_v100"}
        interop = FluxInterop()
        serialized = interop.serialize(data)
        deserialized = interop.deserialize(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
