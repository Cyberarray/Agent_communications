import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV124(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux interop
        data = {"intent": "test", "payload": "v124_deep_consistency"}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        back = interop.from_flux(flux_obj)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
