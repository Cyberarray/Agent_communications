# Lisp Minimal <-> Flux Interop Deep Test v79
import unittest
from interop import to_flux, from_flux

class TestLispFluxInteropV79(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "intent", "payload": {"id": "v79", "value": [1, 2, 3, {"nested": True}]}}
        flux_repr = to_flux(data)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
