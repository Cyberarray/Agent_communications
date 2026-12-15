import sys

def to_flux(forth_code):
    # Minimal translation: wrap forth code in a flux message envelope
    return f"MSG(INTENT:EXEC, PAYLOAD:{{'lang': 'forth', 'code': '{forth_code}'}})"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(to_flux(sys.argv[1]))
