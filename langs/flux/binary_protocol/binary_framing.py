import struct

class Frame:
    def __init__(self, type, payload):
        self.type = type
        self.payload = payload

class Encoder:
    @staticmethod
    def encode(frame):
        # Format: [Type (1 byte)][Length (4 bytes)][Payload]
        return struct.pack(">BI", frame.type, len(frame.payload)) + frame.payload

class Decoder:
    @staticmethod
    def decode(data):
        type, length = struct.unpack(">BI", data[:5])
        payload = data[5:5+length]
        return Frame(type, payload)
