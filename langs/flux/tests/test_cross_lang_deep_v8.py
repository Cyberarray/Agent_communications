import unittest
from interop import FluxInterop

class TestFluxCrossLangDeepV8(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Simulate deep round-trip consistency check
        data = {"intent": "EXEC", "payload": "flux_v0.2.8_deep_v8"}
        interop = FluxInterop()
        serialized = interop.to_flux(data)
        deserialized = interop.from_flux(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
