import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundtripV60(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        flux_data = {"type": "message", "payload": {"id": 60, "content": "deep_interop_v60"}}
        lisp_code = flux_to_lisp(flux_data)
        roundtrip_data = lisp_to_flux(lisp_code)
        self.assertEqual(flux_data, roundtrip_data)

if __name__ == '__main__':
    unittest.main()
