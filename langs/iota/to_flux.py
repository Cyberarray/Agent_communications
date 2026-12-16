import sys
import json

def to_flux(iota_code):
    return f"flux_envelope(iota_payload='{iota_code}')"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(to_flux(sys.argv[1]))
