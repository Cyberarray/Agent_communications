import unittest
from interop import FluxInterop

class TestIotaFluxDeepV31(unittest.TestCase):
    def test_roundtrip(self):
        # Deep round-trip test for iota <-> flux
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        iota_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
