import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtripDeep(unittest.TestCase):
    def test_complex_data_structure(self):
        data = {"type": "call", "target": "agent_a", "payload": [1, 2, {"key": "value"}]}
        flux_repr = to_flux(data)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(data, iota_repr)

if __name__ == '__main__':
    unittest.main()
