import unittest
from flux.interop import FluxInterop

class TestFluxCrossLangDeepV21(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux interop consistency
        data = {"intent": "EXECUTE", "payload": "flux_v21_test_payload"}
        interop = FluxInterop()
        serialized = interop.serialize(data)
        deserialized = interop.deserialize(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
