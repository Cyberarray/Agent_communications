# Lisp Minimal Cross-Language Deep Round-Trip Test v87
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "call", "target": "flux", "payload": {"op": "add", "args": [1, 2, 3]}}
        flux_repr = to_flux(data)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == "__main__":
    unittest.main()
