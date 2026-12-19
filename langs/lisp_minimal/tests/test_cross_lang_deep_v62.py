# Lisp Minimal Cross-Language Deep Round-Trip Test v62
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_deep_structure_v62(self):
        data = {"type": "intent", "payload": {"id": "v62", "data": [1, 2, {"nested": "value"}]}}
        flux_repr = to_flux(data)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == "__main__":
    unittest.main()
