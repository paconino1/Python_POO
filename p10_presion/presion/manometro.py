import statistics


class ManometroDigital:
    def __init__(self, nom_circuito: str) -> None:
        self.circuito = nom_circuito
        self.__presiones_bar: list[float] = []

    @property
    def cantidad_muestras(self) -> int:
        return len(self.__presiones_bar)

    def agregar_presion(self, valor_bar: float) -> None:
        self.__presiones_bar.append(valor_bar)

    def calcular_media_bar(self) -> float:
        if not self.__presiones_bar:
            return 0.0
        return statistics.mean(self.__presiones_bar)
