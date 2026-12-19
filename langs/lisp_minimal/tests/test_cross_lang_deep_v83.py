# Lisp Minimal Cross-Language Deep Round-Trip Test v83
import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV83(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "intent", "payload": {"id": "v83", "value": [1, 2, 3, {"nested": True}]}}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        lisp_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
