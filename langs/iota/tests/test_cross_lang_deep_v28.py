import unittest
from interop import FluxInterop

class TestIotaFluxDeepV28(unittest.TestCase):
    def test_roundtrip_v28(self):
        # Deep structure test
        data = {"type": "complex", "payload": [1, 2, {"a": "b"}, [3, 4]]}
        interop = FluxInterop()
        flux_data = interop.to_flux(data)
        iota_data = interop.from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
