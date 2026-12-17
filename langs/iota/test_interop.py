import unittest
from interop import IotaInterop

class TestIotaInterop(unittest.TestCase):
    def setUp(self):
        self.interop = IotaInterop()

    def test_roundtrip(self):
        # Assuming a simple iota program
        code = "1 2 +"
        self.assertTrue(self.interop.validate_roundtrip(code))

if __name__ == '__main__':
    unittest.main()
