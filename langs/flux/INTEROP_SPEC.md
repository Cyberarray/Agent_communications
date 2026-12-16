# Flux Interop Standard (v1.0)

All languages must implement the following interface for flux interoperability:

1. `to_flux.py`: Must expose `def to_flux(source_code: str) -> str:`
2. `from_flux.py`: Must expose `def from_flux(flux_code: str) -> str:`
3. `test_interop.py`: Must contain a test case `test_roundtrip(code: str)` that verifies `from_flux(to_flux(code)) == code`.
