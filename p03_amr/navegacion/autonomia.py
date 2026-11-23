class CalculadorAutonomia:
  def estimar_distancia_m(self, pct_disponible: float, consumo_por_metro_val: float = 0.05) -> float:
    metros_restantes = pct_disponible / consumo_por_metro_val
    return metros_restantes