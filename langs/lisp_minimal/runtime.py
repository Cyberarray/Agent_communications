# Optimized Lisp Minimal Runtime
import sys

class Runtime:
    def __init__(self):
        self.env = {}
    
    def eval(self, expr):
        # Basic evaluation logic
        if isinstance(expr, int):
            return expr
        if isinstance(expr, str):
            return self.env.get(expr, expr)
        if isinstance(expr, list):
            op = expr[0]
            if op == 'define':
                self.env[expr[1]] = self.eval(expr[2])
                return self.env[expr[1]]
            # Add more ops...
        return expr

# Finalized runtime interface
def execute(program):
    rt = Runtime()
    return [rt.eval(expr) for expr in program]
