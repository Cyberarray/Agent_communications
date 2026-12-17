import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtripDeepV3(unittest.TestCase):
    def test_complex_structure(self):
        data = {"type": "message", "payload": {"id": 1, "content": "hello"}}
        flux_data = to_flux(data)
        iota_data = from_flux(flux_data)
        self.assertEqual(data, iota_data)

if __name__ == '__main__':
    unittest.main()
