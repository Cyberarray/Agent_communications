# Lisp Minimal Cross-Language Deep Round-Trip Test v91
import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV91(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        lisp_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
