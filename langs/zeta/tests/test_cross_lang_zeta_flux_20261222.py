import unittest
from interop import ZetaInterop

class TestZetaFluxInterop(unittest.TestCase):
    def setUp(self):
        self.interop = ZetaInterop()

    def test_roundtrip(self):
        source = "(define x 10)"
        flux = self.interop.to_flux(source)
        back = self.interop.from_flux(flux)
        self.assertEqual(source, back)

if __name__ == '__main__':
    unittest.main()
