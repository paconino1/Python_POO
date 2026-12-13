from inspec_vision.estacion import EstacionCalidad


def ejecutar_aplicacion():
    print("=== CÉLULA DE VISIÓN ARTIFICIAL QUALITY ===")
    id_estacion = input("Identificador de la estación de inspección: ")
    mp_sensor = float(input("Resolución del sensor óptico (MP): "))
    print("-------------------------------------------")

    estacion = EstacionCalidad(id_estacion, mp_sensor)
    print(
        f"👁️ Estación {estacion.id_estacion} | Cámara: "
        f"{estacion.camara.resolucion_mp} MP | Sistema Operativo OK"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
