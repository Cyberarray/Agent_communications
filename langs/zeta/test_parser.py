from parser import parse
result = parse("x := 10")
assert result == {"type": "assignment", "var": "x", "val": "10"}
print("Parser tests passed")
