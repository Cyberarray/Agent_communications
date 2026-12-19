# Iota cross-language deep round-trip test v31
import unittest
from interop import FluxInterop

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v31(self):
        data = {"type": "iota_payload", "value": 31, "meta": "deep_roundtrip"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        iota_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
