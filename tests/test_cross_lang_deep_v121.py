import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV121(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux-iota consistency
        data = {"intent": "EXEC", "payload": "iota_op_v121"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        iota_repr = interop.from_flux(flux_repr, target="iota")
        self.assertEqual(iota_repr["payload"], "iota_op_v121")

if __name__ == "__main__":
    unittest.main()
