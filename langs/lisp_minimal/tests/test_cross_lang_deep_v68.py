# Cross-language round-trip test: lisp_minimal <-> flux (v68)
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v68(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 68]}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
