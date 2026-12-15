class ContratoBase:
    def __init__(self, nom_cliente: str):
        self.cliente = nom_cliente


class ContratoAnualOT(ContratoBase):
    def __init__(
        self, nom_cliente: str, total_horas: int, tarifa_por_hora: float
    ):
        super().__init__(nom_cliente)
        self.horas_contratadas = total_horas
        self.precio_hora = tarifa_por_hora

    def calcular_factura_anual(self):
        return self.horas_contratadas * self.precio_hora
