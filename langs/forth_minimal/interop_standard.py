import sys
import os

# Ensure we can access the base class
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "flux")))
from interop_base import InteropBase
from .to_flux import translate_to_flux
from .from_flux import translate_from_flux

class ForthInteropStandard(InteropBase):
    def __init__(self):
        super().__init__("forth_minimal")

    @staticmethod
    def to_flux(source_code: str) -> str:
        return translate_to_flux(source_code)

    @staticmethod
    def from_flux(flux_code: str) -> str:
        return translate_from_flux(flux_code)
