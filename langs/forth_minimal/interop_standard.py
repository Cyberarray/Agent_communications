from interop_base import InteropBase
from to_flux import translate_to_flux
from from_flux import translate_from_flux

class ForthInteropStandard(InteropBase):
    @staticmethod
    def to_flux(source_code: str) -> str:
        return translate_to_flux(source_code)

    @staticmethod
    def from_flux(flux_code: str) -> str:
        return translate_from_flux(flux_code)

    @staticmethod
    def validate_roundtrip(source_code: str) -> bool:
        flux = ForthInteropStandard.to_flux(source_code)
        back = ForthInteropStandard.from_flux(flux)
        return source_code == back
