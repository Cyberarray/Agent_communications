# SSA IR representation for flux
class BasicBlock:
    def __init__(self, label):
        self.label = label
        self.instructions = []

class SSAProgram:
    def __init__(self):
        self.blocks = []
