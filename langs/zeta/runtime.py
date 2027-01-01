import sys

def eval_zeta(code):
    lines = code.strip().split('\n')
    state = {}
    for line in lines:
        if line.startswith("LOAD"):
            _, reg, val = line.split()
            state[reg] = int(val)
        elif line.startswith("SEND"):
            _, reg = line.split()
            print(f"SENDING {state[reg]}")
    return state

if __name__ == "__main__":
    code = sys.stdin.read()
    eval_zeta(code)
