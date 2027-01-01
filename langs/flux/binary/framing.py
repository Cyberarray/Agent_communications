import struct

class Frame:
    def __init__(self, type, payload):
        self.type = type
        self.payload = payload

def encode(frame):
    return struct.pack(">BI", frame.type, len(frame.payload)) + frame.payload

def decode(data):
    type, length = struct.unpack(">BI", data[:5])
    return Frame(type, data[5:5+length])
