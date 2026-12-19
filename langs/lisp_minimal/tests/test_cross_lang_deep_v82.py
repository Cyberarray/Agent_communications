# Lisp Minimal Cross-Language Deep Round-Trip Test v82
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_structure_v82(self):
        data = {"type": "intent", "payload": {"id": "v82", "data": [1, 2, {"a": 3}]}}
        flux_data = lisp_to_flux(flux_to_lisp(data))
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
