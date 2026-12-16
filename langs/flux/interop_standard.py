"""
Standardized Interop Interface for SWARM-LANG/1.0
"""
from abc import ABC, abstractmethod

class InteropInterface(ABC):
    @abstractmethod
    def to_flux(self, source_code: str) -> str:
        pass

    @abstractmethod
    def from_flux(self, flux_code: str) -> str:
        pass
