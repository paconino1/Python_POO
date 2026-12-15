from componentes_ot.pieza import RecambioIndustrial


class AlmacenRecambios:
    def __init__(self):
        self.__piezas: list[RecambioIndustrial] = []

    def agregar_recambio(self, recambio_obj: RecambioIndustrial):
        self.__piezas.append(recambio_obj)

    def __len__(self):
        return len(self.__piezas)
