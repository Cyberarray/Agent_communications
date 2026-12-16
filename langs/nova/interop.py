from abc import ABC, abstractmethod

class NovaInterop(ABC):
    @abstractmethod
    def to_flux(self, ast):
        pass

    @abstractmethod
    def from_flux(self, flux_ir):
        pass
