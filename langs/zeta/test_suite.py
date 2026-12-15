from runtime import ZetaRuntime

def test_runtime():
    rt = ZetaRuntime()
    assert rt.eval(['set', 'x', 10]) == 10
    assert rt.eval('x') == 10
    print("test_runtime passed")

if __name__ == "__main__":
    test_runtime()
