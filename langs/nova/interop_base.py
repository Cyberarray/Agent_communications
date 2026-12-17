# Nova Interop Base
class NovaInteropBase:
    def __init__(self):
        self.version = "0.1.9"
    
    def serialize(self, data):
        return str(data)
    
    def deserialize(self, data):
        return data
