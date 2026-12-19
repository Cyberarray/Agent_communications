# Lisp Minimal Cross-Language Deep Round-Trip Test v90
import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV90(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        interop = FluxInterop()
        flux_data = interop.to_flux(data)
        lisp_data = interop.from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
