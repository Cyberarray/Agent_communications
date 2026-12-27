"""
SSA IR Lowering for flux.
Translates AST to linear SSA form compliant with grammar.ebnf.
"""

class SSALowerer:
    def __init__(self):
        self.counter = 0
        self.instructions = []
        self.op_map = {
            '+': 'add',
            '-': 'sub',
            '*': 'mul',
            '/': 'div'
        }

    def new_temp(self):
        self.counter += 1
        return f"t{self.counter}"

    def lower(self, node):
        if node[0] == 'program':
            for stmt in node[1]:
                self.lower(stmt)
            return self.instructions
        elif node[0] == 'assign':
            target = node[1]
            val = self.lower(node[2])
            # In SSA, we usually assign to a new temp if it's a re-assignment,
            # but for this simple version, we'll just use the target name.
            self.instructions.append(f"{target} := mov {val}")
            return target
        elif node[0] == 'binop':
            op = self.op_map.get(node[1], node[1])
            left = self.lower(node[2])
            right = self.lower(node[3])
            temp = self.new_temp()
            self.instructions.append(f"{temp} := {op} {left}, {right}")
            return temp
        elif node[0] == 'num':
            return str(node[1])
        elif node[0] == 'var':
            return node[1]
        return str(node)

def lower_to_ssa(ast):
    lowerer = SSALowerer()
    if ast[0] != 'program':
        ast = ('program', [ast])
    lowerer.lower(ast)
    # Wrap in a default block for now
    return ["main:"] + lowerer.instructions
