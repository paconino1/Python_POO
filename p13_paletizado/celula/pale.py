from embalaje.caja import CajaEstandar


class PalePaletizador:
    def __init__(self) -> None:
        self.__cajas: list[CajaEstandar] = []

    @property
    def total_cajas(self) -> int:
        return len(self.__cajas)

    def agregar_caja(self, caja_obj: CajaEstandar) -> None:
        self.__cajas.append(caja_obj)

    def calcular_peso_total_kg(self) -> float:
        return sum(caja.peso_kg for caja in self.__cajas)
