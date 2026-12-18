import unittest
from interop import FluxInterop

class TestLispFluxRoundTripV25(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure round-trip
        data = {"type": "call", "func": "map", "args": [1, 2, 3]}
        interop = FluxInterop()
        lisp_code = interop.to_lisp(data)
        flux_data = interop.from_lisp(lisp_code)
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
