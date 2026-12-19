# Lisp Minimal Cross-Language Deep Round-Trip Test v71
# Validates interoperability with flux Genesis IR
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v71(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
