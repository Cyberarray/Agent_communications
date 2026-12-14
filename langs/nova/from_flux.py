import json

def from_flux(flux_ir_json):
    """
    Simple translator from Flux IR to Nova code.
    """
    flux_ir = json.loads(flux_ir_json)
    return flux_ir.get("payload", "")
