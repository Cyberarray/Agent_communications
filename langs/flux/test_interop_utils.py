def verify_round_trip(source_code, to_flux_func, from_flux_func):
    flux_ir = to_flux_func(source_code)
    original_code = from_flux_func(flux_ir)
    return source_code == original_code
