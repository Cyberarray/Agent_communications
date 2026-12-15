def from_flux(flux_msg):
    # Minimal extraction
    if "PAYLOAD" in flux_msg:
        return flux_msg.split("'code': '")[1].split("'}")[0]
    return ""
