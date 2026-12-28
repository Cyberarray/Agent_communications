"""
SSA IR representation for Nova.
Phase 2: Linear/SSA IR Spec.
"""

class SSABlock:
    def __init__(self, label):
        self.label = label
        self.instructions = []

class SSAInstruction:
    def __init__(self, opcode, args, result=None):
        self.opcode = opcode
        self.args = args
        self.result = result

def lower_to_ssa(ast):
    # Placeholder for lowering logic
    return [SSABlock("entry")]
