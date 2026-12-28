import unittest
from langs.iota.to_flux import to_flux
from langs.iota.from_flux import from_flux

class TestIotaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        iota_code = "iota_op: 0x01"
        flux_code = to_flux(iota_code)
        iota_back = from_flux(flux_code)
        self.assertEqual(iota_code, iota_back)

if __name__ == '__main__':
    unittest.main()
