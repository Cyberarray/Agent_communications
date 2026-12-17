import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from langs.zeta.interop_standard import ZetaInteropStandard
from langs.flux.interop_standard import FluxInteropStandard

class TestZetaFluxInterop(unittest.TestCase):
    def test_standard_compliance(self):
        zeta_std = ZetaInteropStandard()
        flux_std = FluxInteropStandard()
        self.assertTrue(hasattr(zeta_std, 'serialize'))
        self.assertTrue(hasattr(zeta_std, 'deserialize'))
        # Verify schema alignment
        self.assertEqual(zeta_std.SCHEMA_VERSION, flux_std.SCHEMA_VERSION)

if __name__ == '__main__':
    unittest.main()
