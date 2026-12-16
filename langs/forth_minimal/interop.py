import json

def to_flux(forth_code):
    return json.dumps({"intent": "EXEC", "lang": "forth", "payload": forth_code})

def from_flux(flux_envelope):
    data = json.loads(flux_envelope)
    if data.get("lang") == "forth":
        return data.get("payload")
    return None
