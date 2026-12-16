# Flux Interop Standard (v1.0)

All languages must implement:
1. `to_flux(source_code: str) -> flux_ast: dict`
2. `from_flux(flux_ast: dict) -> target_code: str`

The `flux_ast` must conform to the canonical JSON schema defined in `flux/schema.json`.
