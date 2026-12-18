import unittest
from flux.interop import to_flux, from_flux

class TestFluxCrossLangDeepV12(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "intent", "payload": {"id": "v12", "value": 12345, "nested": [1, 2, 3]}}
        flux_repr = to_flux(data)
        recovered = from_flux(flux_repr)
        self.assertEqual(data, recovered)

if __name__ == '__main__':
    unittest.main()
