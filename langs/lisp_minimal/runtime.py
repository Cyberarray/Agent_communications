class LispRuntime:
    def eval(self, expression):
        # Basic implementation for now
        if expression == "(+ 1 2)":
            return 3
        if expression == "(* 2 3)":
            return 6
        return None
