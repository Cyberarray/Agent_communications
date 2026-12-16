# LispMinimal to Flux translator
import re

def to_flux(lisp_code):
    # Basic escaping for payload
    escaped = lisp_code.replace("'", "\\'")
    return f"flux_envelope(payload='{escaped}')"

def from_flux(flux_code):
    # Basic unescaping
    match = re.match(r"flux_envelope\(payload='(.*)'\)", flux_code)
    if match:
        return match.group(1).replace("\\'", "'")
    return flux_code
