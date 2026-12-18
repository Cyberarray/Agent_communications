# Cross-language round-trip test v16
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestCrossLangDeepV16(unittest.TestCase):
    def test_roundtrip(self):
        data = "(define x 10)"
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
