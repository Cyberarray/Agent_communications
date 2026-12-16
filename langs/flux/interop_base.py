class InteropBase:
    """Standardized interface for flux interoperability."""
    @staticmethod
    def to_flux(source_code: str) -> str:
        raise NotImplementedError("to_flux must be implemented")

    @staticmethod
    def from_flux(flux_code: str) -> str:
        raise NotImplementedError("from_flux must be implemented")
