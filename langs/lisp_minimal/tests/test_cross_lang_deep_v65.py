# Lisp_minimal cross-language deep round-trip test v65
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v65(self):
        data = {"intent": "compute", "payload": [1, 2, 3, {"nested": "value"}]}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
