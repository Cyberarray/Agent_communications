# Test for lisp_minimal <-> flux interop
import unittest
from langs.lisp_minimal.interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = "(define x 10)"
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
