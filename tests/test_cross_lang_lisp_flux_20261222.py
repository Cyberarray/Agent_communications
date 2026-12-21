import unittest
from langs.lisp_minimal.interop import LispInterop
from langs.flux.interop import FluxInterop

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        lisp_interop = LispInterop()
        flux_interop = FluxInterop()
        
        original = {"type": "intent", "payload": "ping"}
        flux_data = lisp_interop.export(original)
        recovered = flux_interop.import_data(flux_data)
        
        self.assertEqual(original, recovered)

if __name__ == '__main__':
    unittest.main()
