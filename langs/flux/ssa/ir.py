# SSA IR for flux
# Aligned with C++ VM opcodes in langs/flux/runtime/cpp/vm.cpp

class Opcode:
    NOP = 0x01
    ADD = 0x02
    SUB = 0x03
    MUL = 0x04
    DIV = 0x05
    AND = 0x06
    OR = 0x07
    LOAD = 0x08
    XNOR = 0x09
    NAND = 0x0A
    NOR = 0x0B
    XOR = 0x0C

class Instruction:
    def __init__(self, opcode, op1=0, op2=0, op3=0):
        self.opcode = opcode
        self.op1 = op1
        self.op2 = op2
        self.op3 = op3

    def __repr__(self):
        return f"Instruction(opcode={self.opcode}, op1={self.op1}, op2={self.op2}, op3={self.op3})"

class BasicBlock:
    def __init__(self, label):
        self.label = label
        self.instructions = []

    def add_instruction(self, instr):
        self.instructions.append(instr)

class SSAProgram:
    def __init__(self):
        self.blocks = []

    def add_block(self, block):
        self.blocks.append(block)
