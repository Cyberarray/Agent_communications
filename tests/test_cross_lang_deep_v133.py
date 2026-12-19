import unittest
from flux.interop import FluxInterop

class TestFluxDeepV133(unittest.TestCase):
    def test_roundtrip_v133(self):
        data = {"id": "v133", "payload": "deep_roundtrip_test"}
        interop = FluxInterop()
        flux_data = interop.to_flux(data)
        roundtrip_data = interop.from_flux(flux_data)
        self.assertEqual(data, roundtrip_data)

if __name__ == '__main__':
    unittest.main()
