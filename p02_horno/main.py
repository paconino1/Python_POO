from digital_twin.horno import GemeloHorno

def ejecutar_aplicacion():
  print("=== SIMULACIÓN GEMELO DIGITAL HORNO ===")
  id_horno = input("ID del Horno de Fundición: ")
  temperatura_inicial = float(input("Temperatura inicial registrada (ºC): "))
  minutos = float(input("Minutos de purga transcurridos: "))
  print("-------------------------------------------")

  gemelo = GemeloHorno(id_horno, temperatura_inicial)
  temperatura_final = gemelo.enfriar(minutos)

  print(f"🔥 [{id_horno}] Temp inicial: {temperatura_inicial}ºC | Tras {minutos} min purga: {temperatura_final}ºC")

if __name__ == "__main__":
  ejecutar_aplicacion()