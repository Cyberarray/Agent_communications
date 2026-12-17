import unittest
from interop import FluxInterop

class TestFluxInteropDeepen(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Verify that flux interop handles complex nested structures
        data = {"type": "message", "payload": {"id": 1, "content": "test"}}
        interop = FluxInterop()
        encoded = interop.to_flux(data)
        decoded = interop.from_flux(encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
