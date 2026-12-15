from runtime import ZetaRuntime
from to_flux import to_flux
from from_flux import from_flux

def test_runtime():
    rt = ZetaRuntime()
    assert rt.eval(['set', 'x', 10]) == 10
    assert rt.eval('x') == 10
    print("test_runtime passed")

def test_interop():
    zeta_code = ['set', 'y', 20]
    flux_code = to_flux(zeta_code)
    assert from_flux(flux_code) == zeta_code
    print("test_interop passed")

if __name__ == "__main__":
    test_runtime()
    test_interop()
