import json
import sys

def from_flux(flux_msg):
    try:
        data = json.loads(flux_msg)
        return data["payload"]["code"]
    except (json.JSONDecodeError, KeyError):
        return ""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(from_flux(sys.argv[1]))
