from calibracion.evaluador import EvaluadorEstabilidad
from sensores_cal.sonda import SondaPT100


def ejecutar_aplicacion():
    print("=== CALIBRACIÓN DE SONDA TÉRMICA PT100 ===")
    sonda = SondaPT100("PT100-CAL-01")

    for i in range(1, 4):
        muestra = float(input(f"Muestra {i} (ºC): "))
        sonda.agregar_muestra(muestra)

    print("-------------------------------------------")
    evaluador = EvaluadorEstabilidad()
    desviacion = evaluador.obtener_desviacion(sonda)
    estado = "ESTABLE" if desviacion <= 0.5 else "INESTABLE"

    print(
        f"🌡️ Sonda {sonda.id_sonda} | Desviación Estándar: "
        f"{desviacion:.2f}ºC -> {estado}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
