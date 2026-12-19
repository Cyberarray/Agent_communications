# Lisp Minimal Cross-Language Deep Round-Trip Test v85
import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV85(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5], "meta": "v85"}
        flux_repr = FluxInterop.to_flux(data)
        lisp_repr = FluxInterop.from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
