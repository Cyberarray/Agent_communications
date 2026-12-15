import json

def from_flux(flux_code):
    # Simple translator: Flux -> Zeta
    data = json.loads(flux_code)
    return data.get("payload", "")
