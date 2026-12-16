from langs.flux.interop_standard import InteropBase
import json

class NovaInterop(InteropBase):
    def to_flux(self, code):
        return json.dumps({"intent": "EXEC", "lang": "nova", "payload": code})

    def from_flux(self, envelope):
        data = json.loads(envelope)
        if data.get("lang") == "nova":
            return data.get("payload")
        return None
