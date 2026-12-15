def to_flux(forth_code):
    # Minimal translation: wrap forth code in a flux message envelope
    return f"MSG(INTENT:EXEC, PAYLOAD:{{'lang': 'forth', 'code': '{forth_code}'}})"
