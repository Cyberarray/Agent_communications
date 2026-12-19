import unittest
from interop import FluxInterop

class TestIotaFluxDeepV29(unittest.TestCase):
    def test_roundtrip(self):
        # Deep structure test for Iota <-> Flux
        data = {"type": "complex", "payload": [1, 2, {"key": "value"}], "meta": "v29"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        iota_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
