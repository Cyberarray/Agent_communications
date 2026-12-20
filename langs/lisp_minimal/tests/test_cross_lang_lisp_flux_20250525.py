import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        lisp_repr = from_flux(flux_repr)
        self.assertEqual(original, lisp_repr)

if __name__ == '__main__':
    unittest.main()
