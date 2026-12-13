from cinematica.articulacion import ServoArticulacion


def ejecutar_aplicacion():
    print("=== CONTROL CINEMÁTICO ROBÓTICA ===")
    id_eje = input("Identificador del Eje de la Articulación: ")
    angulo = float(input("Ángulo servomotor asignado (º): "))
    print("-------------------------------------------")

    servo = ServoArticulacion(id_eje, angulo)
    estado = servo.obtener_zona_trabajo()

    print(f"🦾 [ARTICULACIÓN {servo.id_eje}] Ángulo: {servo.angulo_grados}º | Estado: {estado}")


if __name__ == "__main__":
    ejecutar_aplicacion()
