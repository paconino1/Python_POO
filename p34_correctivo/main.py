from correctivos.orden import OrdenReparacion, RecambioUsado


def ejecutar_aplicacion():
    print("=== ORDEN DE MANTENIMIENTO CORRECTIVO ===")
    orden = OrdenReparacion()

    for i in range(1, 3):
        coste = float(input(f"Coste de Recambio {i} (€): "))
        orden.agregar_recambio(RecambioUsado(coste))

    print("-------------------------------------------")
    total = orden.calcular_total_reparacion()
    print(
        f"🔧 Orden de Reparación OT | {orden.total_recambios} Recambios | "
        f"Coste Total: {total:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
