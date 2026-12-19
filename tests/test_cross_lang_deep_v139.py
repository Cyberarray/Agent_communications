import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV139(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux interop
        data = {"intent": "EXECUTE", "payload": "v139_deep_test"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        back = interop.from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
