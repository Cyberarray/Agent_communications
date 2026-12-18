import unittest
from langs.flux.interop import to_flux, from_flux
from langs.lisp_minimal.interop import to_flux as lisp_to_flux, from_flux as lisp_from_flux

class TestCrossLangDeepV8(unittest.TestCase):
    def test_roundtrip_flux_lisp(self):
        data = {"type": "intent", "payload": "compute_v8"}
        flux_repr = to_flux(data)
        lisp_repr = lisp_to_flux(flux_repr)
        back_to_flux = from_flux(lisp_repr)
        self.assertEqual(data, back_to_flux)

if __name__ == '__main__':
    unittest.main()
