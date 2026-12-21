import unittest
import sys
import os
sys.path.append(os.getcwd())

from langs.zeta.runtime import ZetaRuntime
from langs.flux.runtime import execute as flux_execute

class TestZetaFluxInterop(unittest.TestCase):
    def test_zeta_to_flux_arithmetic(self):
        zeta = ZetaRuntime()
        # Zeta: (add 1 2) -> 3
        zeta_expr = ['add', 1, 2]
        result = zeta.eval(zeta_expr)
        self.assertEqual(result, 3)
        
        # Flux: (add 1 2)
        flux_expr = ['add', 1, 2]
        self.assertTrue(flux_execute(flux_expr))

if __name__ == '__main__':
    unittest.main()
