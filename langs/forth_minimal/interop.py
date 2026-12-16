from flux.interop_standard import InteropBase
import json

class ForthInterop(InteropBase):
    def to_flux(self, code):
        return json.dumps({"intent": "EXEC", "lang": "forth", "payload": code})

    def from_flux(self, envelope):
        data = json.loads(envelope)
        if data.get("lang") == "forth":
            return data.get("payload")
        return None
