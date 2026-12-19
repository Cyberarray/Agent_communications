import unittest
from flux.interop import FluxInterop

class TestFluxDeepInteropV122(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"intent": "EXECUTE", "payload": "flux_v122_test"}
        interop = FluxInterop()
        encoded = interop.to_flux(data)
        decoded = interop.from_flux(encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
