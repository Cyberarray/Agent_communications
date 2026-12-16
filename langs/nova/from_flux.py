from .interop import NovaInterop

class FluxToNova(NovaInterop):
    def to_flux(self, ast):
        raise NotImplementedError("Use to_flux.py for forward translation")

    def from_flux(self, flux_ir):
        return flux_ir.get("payload")
