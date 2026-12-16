from interop import ForthInterop
import json

def test_forth_interop():
    interop = ForthInterop()
    code = "1 2 +"
    envelope = interop.to_flux(code)
    assert json.loads(envelope)["lang"] == "forth"
    assert interop.from_flux(envelope) == code

if __name__ == "__main__":
    test_forth_interop()
    print("Forth Interop tests passed.")
