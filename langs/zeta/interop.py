from langs.flux.interop_standard import InteropBase

class ZetaInterop(InteropBase):
    def __init__(self):
        super().__init__("zeta")

    def to_flux(self, source_code):
        import json
        return json.dumps({"type": "zeta_program", "payload": source_code})

    def from_flux(self, flux_code):
        import json
        data = json.loads(flux_code)
        return data["payload"]
