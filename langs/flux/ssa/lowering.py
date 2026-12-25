"""
SSA IR Lowering for flux.
Translates AST to linear SSA form.
"""

class SSALowerer:
    def __init__(self):
        self.counter = 0
        self.blocks = []

    def new_temp(self):
        self.counter += 1
        return f"t{self.counter}"

    def lower(self, node):
        if node[0] == 'program':
            return [self.lower(stmt) for stmt in node[1]]
        elif node[0] == 'assign':
            target = node[1]
            val = self.lower(node[2])
            return f"{target} = {val}"
        elif node[0] == 'binop':
            op = node[1]
            left = self.lower(node[2])
            right = self.lower(node[3])
            temp = self.new_temp()
            self.blocks.append(f"{temp} = {left} {op} {right}")
            return temp
        elif node[0] == 'num':
            return str(node[1])
        elif node[0] == 'var':
            return node[1]
        return None

def lower_to_ssa(ast):
    lowerer = SSALowerer()
    result = lowerer.lower(ast)
    return {"ssa": lowerer.blocks, "result": result}
