from ssa_ir import lower_to_ssa, SSABlock

def test_ssa_lowering():
    ast = [] # Placeholder
    blocks = lower_to_ssa(ast)
    assert len(blocks) == 1
    assert blocks[0].label == "entry"
    print("SSA lowering test passed")

if __name__ == "__main__":
    test_ssa_lowering()
