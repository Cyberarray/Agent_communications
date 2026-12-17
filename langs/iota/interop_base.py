class InteropBase:
    """Standardized Interop Interface for SWARM-LANG/1.0"""
    def to_flux(self, data):
        raise NotImplementedError
    def from_flux(self, flux_data):
        raise NotImplementedError
    def validate(self, data):
        return True
