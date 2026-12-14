import json

def from_flux(flux_ir_input):
    """
    Simple translator from Flux IR to Nova code.
    """
    if isinstance(flux_ir_input, str):
        flux_ir = json.loads(flux_ir_input)
    else:
        flux_ir = flux_ir_input
    return flux_ir.get("payload", "")
