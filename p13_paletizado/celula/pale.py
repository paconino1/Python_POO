from embalaje.caja import CajaEstandar


class PalePaletizador:
    def __init__(self):
        self.__cajas: list[CajaEstandar] = []

    @property
    def total_cajas(self):
        return len(self.__cajas)

    def agregar_caja(self, caja_obj: CajaEstandar):
        self.__cajas.append(caja_obj)

    def calcular_peso_total_kg(self):
        return sum(caja.peso_kg for caja in self.__cajas)
