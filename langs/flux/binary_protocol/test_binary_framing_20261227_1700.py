import unittest
from langs.flux.wire.framing import Frame

class TestBinaryFraming(unittest.TestCase):
    def test_frame_serialization(self):
        # Minimal test for binary framing
        payload = b"hello_world"
        frame = Frame(payload=payload)
        serialized = frame.serialize()
        self.assertTrue(len(serialized) > len(payload))
        self.assertEqual(Frame.deserialize(serialized).payload, payload)

if __name__ == "__main__":
    unittest.main()
