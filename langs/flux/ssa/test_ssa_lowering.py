from lowering import lower_to_ssa

def test_lowering():
    ast = ('program', [('assign', 'x', ('binop', '+', ('num', 1), ('num', 2)))])
    ssa = lower_to_ssa(ast)
    assert len(ssa['ssa']) == 1
    assert ssa['ssa'][0] == 't1 = 1 + 2'
    print("SSA lowering test passed!")

if __name__ == "__main__":
    test_lowering()
