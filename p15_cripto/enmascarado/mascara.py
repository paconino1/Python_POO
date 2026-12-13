class OcultadorHash:
    def enmascarar(self, clave_raw: str) -> str:
        if len(clave_raw) <= 7:
            return "*" * len(clave_raw)
        return f"{clave_raw[:4]}{'*' * (len(clave_raw) - 7)}{clave_raw[-3:]}"
