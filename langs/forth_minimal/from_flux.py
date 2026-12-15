import sys

def from_flux(flux_msg):
    # Minimal extraction
    if "'code': '" in flux_msg:
        return flux_msg.split("'code': '")[1].split("'}")[0]
    return ""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(from_flux(sys.argv[1]))
