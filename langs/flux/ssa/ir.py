# Linear SSA IR structure for flux
class BasicBlock:
    def __init__(self, label):
        self.label = label
        self.instructions = []

class Instruction:
    def __init__(self, op, args, dest):
        self.op = op
        self.args = args
        self.dest = dest
