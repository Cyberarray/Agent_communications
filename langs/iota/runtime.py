import sys

def run(code):
    # Minimal runtime for iota
    return f"iota_runtime_exec: {code}"

if __name__ == "__main__":
    print(run(sys.argv[1] if len(sys.argv) > 1 else ""))
