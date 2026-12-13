from logistica.carretilla import CarretillaElevadora


def ejecutar_aplicacion():
    print("=== PARQUE DE MAQUINARIA INDUSTRIAL ===")
    marca = input("Marca de la carretilla elevadora: ")
    modelo = input("Modelo: ")
    capacidad_tn = float(input("Capacidad máxima de elevación (Tn): "))
    print("-------------------------------------------")

    carretilla = CarretillaElevadora(marca, modelo, capacidad_tn)
    print(carretilla.resumen_tecnico())


if __name__ == "__main__":
    ejecutar_aplicacion()
