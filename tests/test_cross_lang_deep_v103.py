import unittest
from flux.interop import FluxInterop

class TestFluxDeepV103(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"type": "intent", "payload": "deep_v103_test"}
        flux_data = FluxInterop.to_flux(data)
        self.assertEqual(data, FluxInterop.from_flux(flux_data))

if __name__ == '__main__':
    unittest.main()
