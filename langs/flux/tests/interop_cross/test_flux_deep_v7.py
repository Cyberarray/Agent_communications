import unittest
from flux.interop import FluxInterop

class TestFluxDeepInteropV7(unittest.TestCase):
    def test_roundtrip_v7(self):
        # Simulate deep nested structure roundtrip
        data = {"type": "intent", "payload": {"nested": {"value": 42, "list": [1, 2, 3]}}}
        interop = FluxInterop()
        serialized = interop.to_flux(data)
        deserialized = interop.from_flux(serialized)
        self.assertEqual(data, deserialized)

if __name__ == "__main__":
    unittest.main()
