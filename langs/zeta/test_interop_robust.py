import unittest
from langs.zeta.interop_standard import ZetaInteropStandard
from langs.flux.interop_standard import FluxInteropStandard

class TestZetaFluxInteropRobust(unittest.TestCase):
    def test_roundtrip_data(self):
        zeta_std = ZetaInteropStandard()
        data = {"type": "test", "payload": "hello_zeta"}
        serialized = zeta_std.serialize(data)
        deserialized = zeta_std.deserialize(serialized)
        self.assertEqual(data, deserialized)

if __name__ == '__main__':
    unittest.main()
