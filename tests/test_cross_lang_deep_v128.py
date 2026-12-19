import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV128(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Test case v128: Verify deep interop consistency
        data = {"intent": "compute", "payload": [1, 2, 3]}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        self.assertIsNotNone(flux_obj)
        roundtrip = interop.from_flux(flux_obj)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
