import unittest
from langs.flux.to_flux import to_flux
from langs.lisp_minimal.from_flux import from_flux
from langs.lisp_minimal.parser import parse as lisp_parse
from langs.flux.parser import parse as flux_parse

class TestFluxLispRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        # Simple expression
        code = "(add 1 2)"
        # Lisp -> Flux
        flux_repr = to_flux(code)
        # Flux -> Lisp
        lisp_repr = from_flux(flux_repr)
        
        self.assertEqual(lisp_parse(code), lisp_parse(lisp_repr))

if __name__ == '__main__':
    unittest.main()
