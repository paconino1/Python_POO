from rfid.tag import EtiquetaRFID


class ValidadorRFID:
    def comprobar_coincidencia(self, tag_a: EtiquetaRFID, tag_b: EtiquetaRFID):
        return tag_a == tag_b
