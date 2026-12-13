from fluidos.caudal import Caudalimetro


def ejecutar_aplicacion():
    print("=== TELEMETRÍA DE RED DE FLUIDOS ===")
    id_sonda = input("Identificador del caudalímetro: ")
    caudal = float(input("Caudal medido en tubería (L/min): "))
    print("-------------------------------------------")

    caudalimetro = Caudalimetro(id_sonda, caudal)
    estado = caudalimetro.evaluar_alerta_fuga()

    print(
        f"💧 [ALERTA FLUIDOS] Caudalímetro {caudalimetro.id_sonda} registra "
        f"{caudalimetro.caudal_lmin} L/min -> {estado}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
