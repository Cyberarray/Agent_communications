from interop_base import InteropBase

class NovaInterop(InteropBase):
    def __init__(self, runtime):
        super().__init__(runtime)

    def to_flux(self, code):
        # Implementation for nova to flux
        return f"flux_encoded({code})"

    def from_flux(self, flux_code):
        # Implementation for flux to nova
        return f"nova_decoded({flux_code})"
