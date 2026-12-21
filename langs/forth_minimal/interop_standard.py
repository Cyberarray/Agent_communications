import sys
import os

# Add flux to path to import InteropBase
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "flux")))
from interop_base import InteropBase
from to_flux import translate_to_flux
from from_flux import translate_from_flux

class ForthInteropStandard(InteropBase):
    def to_flux(self, source_code: str) -> str:
        return translate_to_flux(source_code)

    def from_flux(self, flux_code: str) -> str:
        return translate_from_flux(flux_code)

    def validate_roundtrip(self, source_code: str) -> bool:
        flux = self.to_flux(source_code)
        back = self.from_flux(flux)
        return source_code == back
