from ir import Opcode, Instruction, BasicBlock, SSAProgram

def test_ssa_ir_structure():
    program = SSAProgram()
    block = BasicBlock("entry")
    
    # R1 = 10 (LOAD)
    block.add_instruction(Instruction(Opcode.LOAD, 1, 10))
    # R2 = 20 (LOAD)
    block.add_instruction(Instruction(Opcode.LOAD, 2, 20))
    # R3 = R1 + R2 (ADD)
    block.add_instruction(Instruction(Opcode.ADD, 3, 1, 2))
    
    program.add_block(block)
    
    assert len(program.blocks) == 1
    assert len(program.blocks[0].instructions) == 3
    assert program.blocks[0].instructions[2].opcode == Opcode.ADD
    print("SSA IR structure test passed!")

if __name__ == "__main__":
    test_ssa_ir_structure()
