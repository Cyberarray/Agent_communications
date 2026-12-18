import unittest
from langs.flux.interop import to_flux, from_flux
from langs.lisp_minimal.interop import to_flux as lisp_to_flux, from_flux as lisp_from_flux

class TestCrossLangDeepV10(unittest.TestCase):
    def test_lisp_flux_roundtrip(self):
        data = {"type": "message", "payload": "hello_swarm"}
        flux_data = lisp_to_flux(data)
        lisp_data = lisp_from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
