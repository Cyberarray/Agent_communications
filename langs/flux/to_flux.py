from interop_base import InteropBase

class FluxInterop(InteropBase):
    @staticmethod
    def to_flux(source_code: str) -> str:
        return f"FLUX_ENVELOPE({source_code})"

    @staticmethod
    def from_flux(flux_code: str) -> str:
        # Flux is the target, so from_flux is identity
        return flux_code
