import unittest
from interop import to_flux, from_flux

class TestCrossLangDeepV21(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "agent_msg", "payload": [1, 2, {"key": "value"}], "meta": "v21"}
        flux_data = to_flux(data)
        roundtrip = from_flux(flux_data)
        self.assertEqual(data, roundtrip)

if __name__ == "__main__":
    unittest.main()
