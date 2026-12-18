import unittest
from interop import to_flux, from_flux

class TestZetaFluxRoundtripDeepV5(unittest.TestCase):
    def test_complex_structure(self):
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "nested", "val": 42}]}
        flux_repr = to_flux(data)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(data, zeta_repr)

if __name__ == '__main__':
    unittest.main()
