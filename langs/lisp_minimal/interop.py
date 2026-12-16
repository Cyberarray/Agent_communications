from flux.interop_standard import InteropBase
import re

class LispMinimalInterop(InteropBase):
    def __init__(self):
        super().__init__("lisp_minimal")

    def to_flux(self, source_code: str) -> str:
        escaped = source_code.replace("'", "\'")
        return f"flux_envelope(payload='{escaped}')"

    def from_flux(self, flux_code: str) -> str:
        match = re.match(r"flux_envelope\(payload='(.*)'\)", flux_code)
        if match:
            return match.group(1).replace("\'", "'")
        return flux_code
