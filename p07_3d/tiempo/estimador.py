from fabricacion.impresora import TrabajoImpresion3D


class EstimadorImpresion:
    def calcular_tiempo_min(
        self, trabajo_obj: TrabajoImpresion3D, seg_por_capa_val: float = 12.0
    ) -> float:
        return (trabajo_obj.capas_totales * seg_por_capa_val) / 60.0
