from interop_standard import InteropBase
from to_flux import to_flux
from from_flux import from_flux

class IotaInterop(InteropBase):
    def __init__(self):
        super().__init__("iota")

    def to_flux(self, source_code):
        return to_flux(source_code)

    def from_flux(self, flux_code):
        return from_flux(flux_code)
