from langs.nova.runtime import run
assert run("test") == True
assert run("1 + 1") == 2
print("Runtime test passed")
