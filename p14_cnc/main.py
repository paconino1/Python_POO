from cnc.mecanizado import LoteMecanizado, OperacionCNC


def ejecutar_aplicacion():
    print("=== CENTRO DE MECANIZADO CNC 5 EJES ===")
    duracion_desbaste = int(input("Duración fase Desbaste (seg): "))
    duracion_acabado = int(input("Duración fase Acabado (seg): "))
    print("-------------------------------------------")

    lote = LoteMecanizado()
    lote.agregar_operacion(OperacionCNC("Desbaste", duracion_desbaste))
    lote.agregar_operacion(OperacionCNC("Acabado", duracion_acabado))

    tiempo_ciclo = lote.obtener_tiempo_ciclo()
    print(
        f"⚙️ Lote CNC 'Programa_01' | {lote.total_fases} Fases | "
        f"Tiempo Ciclo: {tiempo_ciclo}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
