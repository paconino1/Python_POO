from evaluacion_calidad.inspeccion import EvaluadorLote, ItemPieza


def ejecutar_aplicacion():
    print("=== CONTROL DE CALIDAD Y CONFORMIDAD ===")
    conformes = int(input("Piezas conformes aceptadas: "))
    totales = int(input("Piezas totales inspeccionadas: "))
    print("-------------------------------------------")

    evaluador = EvaluadorLote()
    for i in range(totales):
        evaluador.agregar_pieza(ItemPieza(f"PIEZA-{i + 1:03d}", i < conformes))

    nota = evaluador.evaluar_conformidad_global()
    print(f"🔍 Inspección Lote Finalizada | Nota de Calidad: {nota:.2f} / 10")


if __name__ == "__main__":
    ejecutar_aplicacion()
