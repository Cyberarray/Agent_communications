from interop_standard import NovaInterop

def test_roundtrip():
    code = "test_code"
    flux = NovaInterop.to_flux(code)
    back = NovaInterop.from_flux(flux)
    assert code == back
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
