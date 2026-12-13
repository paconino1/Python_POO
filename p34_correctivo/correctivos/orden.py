class RecambioUsado:
    def __init__(self, precio_recambio: float) -> None:
        self.coste = precio_recambio


class OrdenReparacion:
    def __init__(self) -> None:
        self.__recambios: list[RecambioUsado] = []

    @property
    def total_recambios(self) -> int:
        return len(self.__recambios)

    def agregar_recambio(self, recambio_item: RecambioUsado) -> None:
        self.__recambios.append(recambio_item)

    def calcular_total_reparacion(self) -> float:
        return sum(recambio.coste for recambio in self.__recambios)
