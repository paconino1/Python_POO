class ActivoIndustrial:
    def __init__(self, nom_activo: str, valor_inicial_val: float):
        self.denominacion = nom_activo
        self._valor_residual = valor_inicial_val

    @property
    def valor_residual(self):
        return self._valor_residual
