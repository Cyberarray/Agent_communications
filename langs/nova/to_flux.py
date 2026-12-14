import json

def to_flux(nova_ast):
    """Translates Nova AST to Flux IR."""
    # Simple mapping example
    flux_ir = {
        "type": "flux_envelope",
        "payload": nova_ast
    }
    return json.dumps(flux_ir)
