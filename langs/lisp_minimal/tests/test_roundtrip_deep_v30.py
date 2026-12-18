import unittest
from ..interop import to_flux, from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_deep_roundtrip_v30(self):
        # Complex nested structure
        data = {"type": "call", "func": "map", "args": [{"type": "lambda", "body": {"type": "add", "val": 1}}, [1, 2, 3]]}
        flux_repr = to_flux(data)
        back = from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
