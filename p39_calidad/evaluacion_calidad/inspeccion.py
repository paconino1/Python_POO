class ItemPieza:
    def __init__(self, id_pieza_in: str, estado_ok: bool) -> None:
        self.id_pieza = id_pieza_in
        self.es_conforme = estado_ok


class EvaluadorLote:
    def __init__(self) -> None:
        self.__piezas: list[ItemPieza] = []

    def agregar_pieza(self, pieza_item: ItemPieza) -> None:
        self.__piezas.append(pieza_item)

    def evaluar_conformidad_global(self) -> float:
        if not self.__piezas:
            return 0.0
        conformes = sum(1 for pieza in self.__piezas if pieza.es_conforme)
        return (conformes / len(self.__piezas)) * 10.0
