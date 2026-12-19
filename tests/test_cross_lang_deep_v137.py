import unittest
from flux.interop import FluxInterop

class TestFluxDeepRoundTripV137(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "EXECUTE", "payload": "v137_deep_test_payload"}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        roundtrip = interop.from_flux(flux_obj)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
