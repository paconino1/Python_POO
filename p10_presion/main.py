from presion.manometro import ManometroDigital


def ejecutar_aplicacion():
    print("=== TELEMETRÍA DE RED NEUMÁTICA ===")
    nom_circuito = input("Nombre del circuito neumático: ")
    manometro = ManometroDigital(nom_circuito)

    for i in range(1, 4):
        muestra = float(input(f"Presión muestra {i} (bar): "))
        manometro.agregar_presion(muestra)

    print("-------------------------------------------")
    media = manometro.calcular_media_bar()
    print(
        f"🎈 {manometro.circuito} | {manometro.cantidad_muestras} Muestras | "
        f"Presión media: {media:.2f} bar"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
