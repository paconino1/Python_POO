from celdas.robotica import CeldaRobotizada


def ejecutar_aplicacion():
    print("=== VALORACIÓN DE ACTIVOS INDUSTRIALES ===")
    denominacion = input("Denominación del activo industrial: ")
    valor_inicial = float(input("Valor inicial contractual (€): "))
    pct_amort = float(input("Porcentaje de amortización anual (%): "))
    print("-------------------------------------------")

    celda = CeldaRobotizada(denominacion, valor_inicial, pct_amort)
    valor_actual = celda.aplicar_amortizacion()

    print(f"🏢 {celda.denominacion} | Valor tras amortización: {valor_actual:.2f}€")


if __name__ == "__main__":
    ejecutar_aplicacion()
