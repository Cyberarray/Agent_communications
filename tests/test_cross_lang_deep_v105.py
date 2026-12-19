import unittest
from flux.interop import FluxInterop

class TestFluxDeepRoundTripV105(unittest.TestCase):
    def test_roundtrip_v105(self):
        data = {"type": "test", "payload": "deep_v105_data"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        roundtrip = interop.from_flux(flux_repr)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
