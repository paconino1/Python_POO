class CargaElectrica:
    def __init__(self, lectura_amperios: float) -> None:
        self.amperios = lectura_amperios

    def __add__(self, carga_otra: "CargaElectrica") -> "CargaElectrica":
        if not isinstance(carga_otra, CargaElectrica):
            return NotImplemented
        return CargaElectrica(self.amperios + carga_otra.amperios)
