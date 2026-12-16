from langs.zeta.interop import ZetaInterop

def test_roundtrip():
    interop = ZetaInterop()
    code = "print('hello')"
    assert interop.validate_roundtrip(code) == True
    print("Roundtrip successful")

if __name__ == "__main__":
    test_roundtrip()
