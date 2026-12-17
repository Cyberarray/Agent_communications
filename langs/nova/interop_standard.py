import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from langs.flux.interop_base import InteropBase

class NovaInterop(InteropBase):
    @staticmethod
    def to_flux(source_code: str) -> str:
        return f"nova_to_flux({source_code})"

    @staticmethod
    def from_flux(flux_code: str) -> str:
        return flux_code.replace("nova_to_flux(", "").replace(")", "")
