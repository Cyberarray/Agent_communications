import sys
import json

def to_flux(iota_code):
    # Simple mapping: iota expression -> flux expression
    # Assuming iota uses a prefix notation similar to flux
    return f"(flux:iota_bridge {iota_code})"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(to_flux(sys.argv[1]))
