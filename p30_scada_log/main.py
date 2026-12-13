from reportes_scada.exportador import FormateadorLOG


def ejecutar_aplicacion():
    print("=== GENERADOR DE REGISTROS LOG SCADA ===")
    codigo_rep = input("Introduce el código de reporte asignado: ")
    print("-------------------------------------------")

    formateador = FormateadorLOG(codigo_rep)
    print(f"📄 [REPORTE SCADA OK] Archivo registrado: {formateador.generar_nombre()}")


if __name__ == "__main__":
    ejecutar_aplicacion()
