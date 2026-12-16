import json
import sys

def to_flux(forth_code):
    return json.dumps({"intent": "EXEC", "payload": {"lang": "forth", "code": forth_code}})

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(to_flux(sys.argv[1]))
