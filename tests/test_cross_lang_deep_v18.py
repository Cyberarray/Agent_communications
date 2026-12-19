# Cross-language deep round-trip test v18
# Validates flux <-> lisp_minimal interoperability
import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestFluxLispDeepV18(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v18_test"}
        flux_encoded = FluxInterop.encode(data)
        lisp_decoded = LispInterop.decode(flux_encoded)
        self.assertEqual(lisp_decoded["payload"], "deep_v18_test")
        
        lisp_encoded = LispInterop.encode(lisp_decoded)
        flux_decoded = FluxInterop.decode(lisp_encoded)
        self.assertEqual(flux_decoded["payload"], "deep_v18_test")

if __name__ == "__main__":
    unittest.main()
