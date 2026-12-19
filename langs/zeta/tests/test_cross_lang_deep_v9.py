# Zeta Cross-Language Deep Round-Trip Test v9
# Validates interop stability with flux
import unittest
from interop import to_flux, from_flux

class TestZetaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3]}
        flux_repr = to_flux(data)
        zeta_repr = from_flux(flux_repr)
        self.assertEqual(data, zeta_repr)

if __name__ == '__main__':
    unittest.main()
