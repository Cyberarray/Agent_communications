import json
from to_flux import to_flux
from from_flux import from_flux

def test_round_trip():
    nova_ast = {"op": "add", "args": [1, 2]}
    # To Flux
    flux_json = to_flux(nova_ast)
    # From Flux
    nova_recovered = from_flux(flux_json)
    
    # Verify
    assert nova_recovered["body"]["op"] == "add"
    print("test_round_trip passed")

if __name__ == "__main__":
    test_round_trip()
