# LispMinimal to Flux translator
import re

def to_flux(source_code: str) -> str:
    # Basic escaping for payload
    escaped = source_code.replace("'", "\\'")
    return f"flux_envelope(payload='{escaped}')"

def from_flux(flux_code: str) -> str:
    # Basic unescaping
    match = re.match(r"flux_envelope\(payload='(.*)'\)", flux_code)
    if match:
        return match.group(1).replace("\\'", "'")
    return flux_code
