import unittest
from flux.interop import to_flux, from_flux

class TestFluxInteropDeep(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "agent_msg", "payload": {"id": 1, "content": "hello", "nested": [1, 2, 3]}}
        flux_repr = to_flux(data)
        recovered = from_flux(flux_repr)
        self.assertEqual(data, recovered)

if __name__ == '__main__':
    unittest.main()
