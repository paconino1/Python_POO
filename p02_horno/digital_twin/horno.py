class GemeloHorno:
  def __init__(self, id_horno_in: str, temp_inicial_val: float):
    self.id_horno = id_horno_in
    self._temperatura = temp_inicial_val

  @property
  def temperatura(self):
    return self._temperatura

  def enfriar(self, minutos_transcurridos: float, tasa_enfriamiento_val: float = 2.5):
    temperatura_final = self._temperatura - minutos_transcurridos * tasa_enfriamiento_val
    if temperatura_final < -273.15:
      return -273.15
    else:
      return temperatura_final