import unittest
from flux.interop import FluxInterop

class TestFluxDeepRoundTripV117(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"intent": "test", "payload": "v117_deep_roundtrip"}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        back = interop.from_flux(flux_obj)
        self.assertEqual(data, back)

if __name__ == "__main__":
    unittest.main()
