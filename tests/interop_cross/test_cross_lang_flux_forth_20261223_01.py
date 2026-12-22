# Test cross-language round-trip between flux and forth_minimal
import unittest
from langs.flux.interop import to_forth, from_forth
from langs.forth_minimal.interop import to_flux, from_flux

class TestFluxForthInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        forth_code = to_forth(data)
        flux_data = from_forth(forth_code)
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
