from interop import IotaInterop

def test_roundtrip():
    code = "1 + 2"
    flux = IotaInterop.to_flux(code)
    assert IotaInterop.from_flux(flux) == code
    print("Roundtrip test passed")

if __name__ == "__main__":
    test_roundtrip()
