class SondaPT100:
    def __init__(self, id_sonda_in: str) -> None:
        self.id_sonda = id_sonda_in
        self.__muestras: list[float] = []

    @property
    def muestras(self) -> list[float]:
        return list(self.__muestras)

    def agregar_muestra(self, temp_medida: float) -> None:
        self.__muestras.append(temp_medida)
