from .interop_base import InteropBase

class ForthInterop(InteropBase):
    def __init__(self):
        super().__init__("forth_minimal")

    def to_flux(self, source_code: str) -> str:
        return f"flux_forth_wrap({source_code})"

    def from_flux(self, flux_code: str) -> str:
        return flux_code.replace("flux_forth_wrap(", "").replace(")", "")
