from celula_info.estado import CeldaRobotizadaInfo


def ejecutar_aplicacion():
    print("=== REPRESENTACIÓN DUNDER CÉLULA ROBÓTICA ===")
    nombre = input("Nombre de la celda robótica: ")
    ip = input("Dirección IP del controlador: ")
    print("-------------------------------------------")

    celda = CeldaRobotizadaInfo(nombre, ip)
    print(f"🤖 __str__: {celda} | __repr__: {repr(celda)}")


if __name__ == "__main__":
    ejecutar_aplicacion()
