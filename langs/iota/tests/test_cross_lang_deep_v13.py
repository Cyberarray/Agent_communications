# Iota Cross-Language Deep Round-Trip Test v13
# Validates interoperability with flux Genesis IR
import unittest
from interop import to_flux, from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip_v13(self):
        data = {"type": "iota_op", "payload": "deep_v13_test_sequence"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == "__main__":
    unittest.main()
