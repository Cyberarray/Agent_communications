def from_flux(data):
    if data.startswith("FLUX_ENVELOPE("):
        return data[15:-1]
    return data
