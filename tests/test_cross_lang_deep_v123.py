import unittest
from flux.interop import FluxInterop

class TestFluxDeepV123(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux interop
        data = {"intent": "test", "payload": "v123_deep_consistency"}
        interop = FluxInterop()
        flux_encoded = interop.to_flux(data)
        decoded = interop.from_flux(flux_encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
