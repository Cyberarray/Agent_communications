import json
from from_flux import from_flux

def test_from_flux():
    flux_ir = json.dumps({"type": "message", "payload": "print('hello')"})
    nova_code = from_flux(flux_ir)
    assert nova_code == "print('hello')"
    print("test_from_flux passed")

if __name__ == "__main__":
    test_from_flux()
