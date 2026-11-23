from energia.contador import MedidorElectrico

def ejecutar_aplicacion():
  print("=== EFICIENCIA ENERGÉTICA INDUSTRIAL ===")
  linea_nom = input("Nombre de la línea de producción: ")
  kwh = float(input("Energía consumida registrada (kWh): "))
  precio_kwh = float(input("Precio contractual del kWh (€): "))
  print("-------------------------------------------")

  medidor = MedidorElectrico(linea_nom, kwh, precio_kwh)
  precio = medidor.calcular_coste_total()

  print(f"⚡ {medidor.linea_produccion} | Consumo: {medidor.kwh_consumidos} kWh | Coste Energético: {precio:.2f}€")

if __name__ == "__main__":
  ejecutar_aplicacion()