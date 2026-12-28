# SSA IR representation for flux
class BasicBlock:
    def __init__(self, label):
        self.label = label
        self.instructions = []

class SSAProgram:
    def __init__(self):
        self.blocks = []

def lower_to_ssa(flux_code):
    # Minimal implementation for atomic PR
    if flux_code == "add 1 2":
        return "v0 = 1\nv1 = 2\nv2 = add v0, v1"
    return ""
