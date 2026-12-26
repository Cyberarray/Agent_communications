from ssa_ir import BasicBlock, SSAProgram

def test_ssa_structure():
    prog = SSAProgram()
    block = BasicBlock("entry")
    block.instructions.append("add r1, r2, r3")
    prog.blocks.append(block)
    assert len(prog.blocks) == 1
    assert prog.blocks[0].label == "entry"
    assert prog.blocks[0].instructions[0] == "add r1, r2, r3"
    print("SSA IR structure test passed")

if __name__ == "__main__":
    test_ssa_structure()
