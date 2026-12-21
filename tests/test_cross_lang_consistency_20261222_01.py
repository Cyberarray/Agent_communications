import unittest
from langs.flux.interop import FluxInterop
from langs.forth_minimal.interop import ForthInterop
from langs.lisp_minimal.interop import LispInterop
from langs.nova.interop import NovaInterop
from langs.zeta.interop import ZetaInterop
from langs.iota.interop import IotaInterop

class TestCrossLangConsistency(unittest.TestCase):
    def test_all_interop_interfaces(self):
        interops = [
            FluxInterop(),
            ForthInterop(),
            LispInterop(),
            NovaInterop(),
            ZetaInterop(),
            IotaInterop()
        ]
        test_data = {"key": "value", "list": [1, 2, 3]}
        for interop in interops:
            exported = interop.export(test_data)
            imported = interop.import_data(exported)
            self.assertEqual(test_data, imported, f"Failed roundtrip for {interop.lang_name}")

if __name__ == "__main__":
    unittest.main()
