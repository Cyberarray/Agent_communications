# Cross-language round-trip test v29
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v29(self):
        data = "(define x 29)"
        flux = to_flux(data)
        lisp = from_flux(flux)
        self.assertEqual(data, lisp)

if __name__ == '__main__':
    unittest.main()
