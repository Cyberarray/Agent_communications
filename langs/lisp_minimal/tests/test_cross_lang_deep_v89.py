# Lisp Minimal Cross-Language Deep Round-Trip Test v89
import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV89(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test_deep_v89", "payload": [1, 2, 3, {"a": "b"}]}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        lisp_repr = interop.from_flux(flux_repr)
        self.assertEqual(data, lisp_repr)

if __name__ == '__main__':
    unittest.main()
