import unittest
from flux.interop import FluxInterop

class TestFluxDeepInteropV109(unittest.TestCase):
    def test_roundtrip_v109(self):
        data = {"intent": "compute", "payload": "v109_deep_test"}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        back = interop.from_flux(flux_obj)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
