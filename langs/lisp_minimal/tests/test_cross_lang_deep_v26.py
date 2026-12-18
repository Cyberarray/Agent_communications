import unittest
from interop import to_flux, from_flux

class TestCrossLangDeepV26(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "agent_msg", "payload": [1, 2, {"key": "value"}], "intent": "sync"}
        flux_repr = to_flux(data)
        back = from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
