import unittest
from interop_standard import ForthInteropStandard

class TestForthInteropRobust(unittest.TestCase):
    def setUp(self):
        self.standard = ForthInteropStandard()

    def test_complex_roundtrip(self):
        cases = [
            "10 20 + .",
            ": square dup * ; 5 square .",
            "variable x 10 x ! x @ ."
        ]
        for code in cases:
            flux = self.standard.to_flux(code)
            back = self.standard.from_flux(flux)
            self.assertEqual(code, back, f"Failed roundtrip for: {code}")

if __name__ == "__main__":
    unittest.main()
