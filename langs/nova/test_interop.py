import json
from to_flux import to_flux

def test_to_flux():
    nova_ast = {"op": "add", "args": [1, 2]}
    flux_json = to_flux(nova_ast)
    flux_data = json.loads(flux_json)
    assert flux_data["intent"] == "EXECUTE"
    assert flux_data["source"] == "nova"
    assert flux_data["payload"]["body"]["op"] == "add"
    print("test_to_flux passed")

if __name__ == "__main__":
    test_to_flux()
