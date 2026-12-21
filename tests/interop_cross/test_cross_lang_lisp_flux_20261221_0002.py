import unittest
from langs.lisp_minimal.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestLispFluxInterop2(unittest.TestCase):
    def test_roundtrip_complex(self):
        lisp_code = "(add (mul 2 3) 4)"
        flux_ir = to_flux(lisp_code)
        lisp_back = from_flux(flux_ir)
        self.assertEqual(lisp_code, lisp_back)

if __name__ == '__main__':
    unittest.main()
