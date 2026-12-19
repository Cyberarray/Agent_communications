# Flux cross-language deep round-trip test v138
import unittest
from flux.interop import FluxInterop

class TestFluxDeepRoundTripV138(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "EXECUTE", "payload": "flux_v138_payload"}
        interop = FluxInterop()
        flux_obj = interop.serialize(data)
        self.assertIsNotNone(flux_obj)
        recovered = interop.deserialize(flux_obj)
        self.assertEqual(recovered["payload"], "flux_v138_payload")

if __name__ == "__main__":
    unittest.main()
