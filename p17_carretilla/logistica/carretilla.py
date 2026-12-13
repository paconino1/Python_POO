from base_maquinaria.padre import Maquinaria


class CarretillaElevadora(Maquinaria):
    def __init__(self, marca_in: str, modelo_in: str, capacidad_tn: float) -> None:
        super().__init__(marca_in, modelo_in)
        self.carga_max_toneladas = capacidad_tn

    def resumen_tecnico(self) -> str:
        return (
            f"🚜 Carretilla registrada: {self.marca} {self.modelo} "
            f"(Carga máx: {self.carga_max_toneladas} Tn)"
        )
