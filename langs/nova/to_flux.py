import json

def to_flux(nova_code):
    """
    Simple translator from Nova AST/code to Flux IR.
    Nova uses a specific structure that needs mapping to Flux envelopes.
    """
    # Placeholder implementation for interop logic
    flux_ir = {
        "intent": "EXECUTE",
        "payload": nova_code,
        "source": "nova"
    }
    return json.dumps(flux_ir)
