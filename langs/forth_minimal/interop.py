# Forth Interop Module
from .to_flux import to_flux
from .from_flux import from_flux
from .interop_standard import InteropStandard

class ForthInterop(InteropStandard):
    def __init__(self):
        super().__init__("forth_minimal")

    def export(self, data):
        return to_flux(data)

    def import_data(self, flux_data):
        return from_flux(flux_data)
