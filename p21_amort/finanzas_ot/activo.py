class ActivoIndustrial:
    def __init__(self, nom_activo: str, valor_inicial_val: float) -> None:
        self.denominacion = nom_activo
        self._valor_residual = valor_inicial_val

    @property
    def valor_residual(self) -> float:
        return self._valor_residual
