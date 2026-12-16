import sys

def from_flux(flux_code):
    if "iota_payload" in flux_code:
        return flux_code.split("'")[1]
    return ""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(from_flux(sys.argv[1]))
