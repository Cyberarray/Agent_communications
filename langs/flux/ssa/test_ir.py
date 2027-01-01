from ir import BasicBlock, Instruction
def test_ssa_structure():
    bb = BasicBlock("entry")
    inst = Instruction("add", ["a", "b"], "c")
    bb.instructions.append(inst)
    assert bb.label == "entry"
    assert bb.instructions[0].op == "add"
    print("SSA IR structure test passed")
if __name__ == "__main__":
    test_ssa_structure()
