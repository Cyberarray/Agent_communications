import sys
import json

def to_flux(iota_code):
    # Improved mapping: iota expression -> flux expression
    # Ensure it conforms to flux grammar: (flux:iota_bridge <expression>)
    # For now, just wrap it.
    return f"(flux:iota_bridge {iota_code.strip()})"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(to_flux(sys.argv[1]))
    else:
        # Default test case
        print(to_flux("1 + 2"))
