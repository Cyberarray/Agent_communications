import sys

def from_flux(flux_code):
    # Strip flux bridge
    if flux_code.startswith("(flux:iota_bridge "):
        return flux_code[len("(flux:iota_bridge "):-1]
    return flux_code

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(from_flux(sys.argv[1]))
