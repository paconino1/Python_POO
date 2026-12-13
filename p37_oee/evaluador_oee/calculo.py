from oee_data.metricas import FactorOEE


class EvaluadorOEE:
    def calcular_oee_porcentaje(self, factor_obj: FactorOEE) -> float:
        return (
            factor_obj.disponibilidad
            * factor_obj.rendimiento
            * factor_obj.calidad
            * 100.0
        )
