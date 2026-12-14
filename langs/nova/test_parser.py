from parser import parse
assert parse("(add 1 2)") == ['add', '1', '2']
assert parse("(list (a 1) (b 2))") == ['list', ['a', '1'], ['b', '2']]
print("Parser tests passed")
