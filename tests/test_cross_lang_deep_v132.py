import unittest
from flux.interop import FluxInterop

class TestFluxDeepV132(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test v132
        data = {"intent": "EXECUTE", "payload": "v132_deep_test_payload"}
        interop = FluxInterop()
        serialized = interop.serialize(data)
        deserialized = interop.deserialize(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
