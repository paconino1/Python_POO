from electrotecnia.circuito import CargaElectrica


def ejecutar_aplicacion():
    print("=== CÁLCULO DE LÍNEAS DE DISTRIBUCIÓN ===")
    amp_1 = float(input("Intensidad Línea 1 (Amperios): "))
    amp_2 = float(input("Intensidad Línea 2 (Amperios): "))
    print("-------------------------------------------")

    carga_1 = CargaElectrica(amp_1)
    carga_2 = CargaElectrica(amp_2)
    carga_total = carga_1 + carga_2

    print(
        f"⚡ Carga 1 ({carga_1.amperios}A) + Carga 2 ({carga_2.amperios}A) = "
        f"Total: {carga_total.amperios:.2f} Amperios"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
