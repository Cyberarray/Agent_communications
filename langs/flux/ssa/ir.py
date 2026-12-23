# SSA IR representation for flux
class BasicBlock:
    def __init__(self, name):
        self.name = name
        self.instructions = []

class SSAProgram:
    def __init__(self):
        self.blocks = []
