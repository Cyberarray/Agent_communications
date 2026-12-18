import unittest
from interop import to_flux, from_flux

class TestNovaFluxRoundtripDeep(unittest.TestCase):
    def test_complex_structure(self):
        original = {"type": "call", "target": "agent_a", "payload": {"data": [1, 2, 3], "meta": {"id": "x"}}}
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

if __name__ == '__main__':
    unittest.main()
