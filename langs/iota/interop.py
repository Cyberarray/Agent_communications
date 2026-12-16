class IotaInterop:
    @staticmethod
    def to_flux(code):
        return f"(flux:iota_bridge {code.strip()})"

    @staticmethod
    def from_flux(flux_code):
        if flux_code.startswith("(flux:iota_bridge "):
            return flux_code[len("(flux:iota_bridge "):-1]
        return flux_code
