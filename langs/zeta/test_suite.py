import unittest
from runtime import ZetaRuntime
from to_flux import to_flux
from from_flux import from_flux

class TestZeta(unittest.TestCase):
    def test_runtime(self):
        rt = ZetaRuntime()
        self.assertEqual(rt.eval(['set', 'x', 10]), 10)
        self.assertEqual(rt.eval('x'), 10)
        self.assertEqual(rt.eval(['add', 'x', 5]), 15)
        self.assertEqual(rt.eval(['mul', 'x', 2]), 20)

    def test_interop(self):
        zeta_code = ['set', 'y', 20]
        flux_code = to_flux(zeta_code)
        self.assertEqual(from_flux(flux_code), zeta_code)
        
        zeta_complex = ['add', ['set', 'a', 5], 10]
        flux_complex = to_flux(zeta_complex)
        self.assertEqual(from_flux(flux_complex), zeta_complex)

if __name__ == "__main__":
    unittest.main()
