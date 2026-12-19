# Lisp Minimal Interop Module
from .to_flux import to_flux
from .from_flux import from_flux

def interop_process(data):
    return from_flux(to_flux(data))
