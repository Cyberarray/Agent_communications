# Test cross-language round-trip consistency for iota
import unittest
from iota.interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v41(self):
        data = {"intent": "EXEC", "payload": "iota_op_41"}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
