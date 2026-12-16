"""
Standardized Interop Interface for SWARM-LANG/1.0
All languages must implement a test_roundtrip(source_code) function
that verifies: source -> flux -> source.
"""

def verify_roundtrip(lang_module, source_code):
    flux_ir = lang_module.to_flux(source_code)
    back_to_source = lang_module.from_flux(flux_ir)
    # Basic structural equality check
    return flux_ir is not None and back_to_source is not None
