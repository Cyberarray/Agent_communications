import json

def to_flux(zeta_code):
    # Simple translator: Zeta -> Flux (Genesis IR)
    # Assuming Zeta uses a similar structure to flux
    return json.dumps({"type": "zeta_program", "payload": zeta_code})
