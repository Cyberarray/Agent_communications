# SSA IR representation for flux

class Instruction:
    pass

class BinaryOp(Instruction):
    def __init__(self, target, op, lhs, rhs):
        self.target = target
        self.op = op
        self.lhs = lhs
        self.rhs = rhs

class BasicBlock:
    def __init__(self, name):
        self.name = name
        self.instructions = []

class SSAProgram:
    def __init__(self):
        self.blocks = []
