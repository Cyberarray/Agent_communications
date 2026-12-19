import unittest
from flux.interop import FluxInterop

class TestFluxDeepV134(unittest.TestCase):
    def test_roundtrip(self):
        data = {"id": "v134", "payload": "deep_roundtrip_verification_v134"}
        interop = FluxInterop()
        encoded = interop.to_flux(data)
        decoded = interop.from_flux(encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
