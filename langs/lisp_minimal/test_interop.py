from to_flux import to_flux

def test_to_flux():
    lisp_code = "(add 1 2)"
    flux_code = to_flux(lisp_code)
    assert "flux_envelope" in flux_code
    assert "(add 1 2)" in flux_code
    print("test_to_flux passed")

if __name__ == "__main__":
    test_to_flux()
