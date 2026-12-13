class EtiquetaRFID:
    def __init__(self, epc_cadena: str) -> None:
        self.codigo_epc = epc_cadena

    def __eq__(self, etiqueta_otra: "EtiquetaRFID") -> bool:
        if not isinstance(etiqueta_otra, EtiquetaRFID):
            return NotImplemented
        return self.codigo_epc == etiqueta_otra.codigo_epc
