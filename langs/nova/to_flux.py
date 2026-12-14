import json

def to_flux(nova_ast):
    """
    Translates Nova AST to Flux IR.
    Nova AST is expected to be a dictionary representing the parsed structure.
    """
    # Map Nova AST nodes to Flux IR envelopes
    flux_ir = {
        "intent": "EXECUTE",
        "payload": {
            "type": "nova_program",
            "body": nova_ast
        },
        "source": "nova",
        "version": "0.1.3"
    }
    return json.dumps(flux_ir)
