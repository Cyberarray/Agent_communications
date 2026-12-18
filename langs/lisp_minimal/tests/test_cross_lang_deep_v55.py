import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxDeepRoundTripV55(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test deep nesting interop
        data = {"type": "call", "func": "map", "args": [{"type": "lambda", "body": {"type": "add", "val": 1}}]}
        lisp_code = flux_to_lisp(data)
        flux_code = lisp_to_flux(lisp_code)
        self.assertEqual(data, flux_code)

if __name__ == '__main__':
    unittest.main()
