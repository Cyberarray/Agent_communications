from .interop import NovaInterop

class NovaToFlux(NovaInterop):
    def to_flux(self, ast):
        return {"type": "flux_envelope", "payload": ast}
    
    def from_flux(self, flux_ir):
        raise NotImplementedError("Use from_flux.py for reverse translation")
