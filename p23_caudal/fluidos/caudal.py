from sensores_f.base import SensorFlujo


class Caudalimetro(SensorFlujo):
    def __init__(self, id_sonda_in: str, caudal_medido: float) -> None:
        super().__init__(id_sonda_in)
        self.caudal_lmin = caudal_medido

    def evaluar_alerta_fuga(self) -> str:
        if self.caudal_lmin < 10.0:
            return "ALERTA_FUGA"
        return "NORMAL"
