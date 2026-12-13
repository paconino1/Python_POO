from finanzas_ot.activo import ActivoIndustrial


class CeldaRobotizada(ActivoIndustrial):
    def __init__(
        self, nom_activo: str, valor_inicial_val: float, pct_amort: float
    ) -> None:
        super().__init__(nom_activo, valor_inicial_val)
        self.factor_amortizacion = pct_amort

    def aplicar_amortizacion(self) -> float:
        self._valor_residual *= 1.0 - (self.factor_amortizacion / 100.0)
        return self._valor_residual
