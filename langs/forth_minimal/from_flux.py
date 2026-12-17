def translate_from_flux(flux_code: str) -> str:
    return flux_code.replace("flux_forth(", "").replace(")", "")
