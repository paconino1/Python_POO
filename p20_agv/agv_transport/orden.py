class OrdenTransporte:
    def __init__(self, tarifa_inicial: float) -> None:
        self.coste_base = tarifa_inicial

    def calcular_coste(self) -> float:
        return self.coste_base


class EnvioInterplanta(OrdenTransporte):
    def __init__(self, tarifa_inicial: float, nave_destino: str) -> None:
        super().__init__(tarifa_inicial)
        self.planta_destino = nave_destino

    def calcular_coste(self) -> float:
        return super().calcular_coste() + 15.0
