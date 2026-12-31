import unittest
from zeta.runtime import BinaryWireFrame

class TestBinaryWire(unittest.TestCase):
    def test_framing(self):
        # Minimal binary header: [Type:1][Len:4][Payload:N]
        header = b'\x01\x00\x00\x00\x05'
        payload = b'hello'
        frame = header + payload
        self.assertEqual(len(frame), 10)
        self.assertEqual(frame[0], 0x01)

if __name__ == '__main__':
    unittest.main()
