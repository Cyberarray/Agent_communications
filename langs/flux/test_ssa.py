from ssa_ir import BasicBlock, SSAProgram
def test_ssa():
    bb = BasicBlock("entry")
    prog = SSAProgram()
    prog.blocks.append(bb)
    assert len(prog.blocks) == 1
    assert prog.blocks[0].label == "entry"
    print("SSA IR test passed")
if __name__ == "__main__":
    test_ssa()
