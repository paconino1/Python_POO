class TrabajoImpresion3D:
    def __init__(self, id_pieza_in: str, num_capas: int):
        self.id_pieza = id_pieza_in
        self.capas_totales = num_capas
        self.gramos_por_capa = 0.15

    def calcular_material_g(self) -> float:
        return self.capas_totales * self.gramos_por_capa
