from almacenes.inventario_ot import AlmacenRecambios
from componentes_ot.pieza import RecambioIndustrial


def ejecutar_aplicacion():
    print("=== INVENTARIO DE RECAMBIOS INDUSTRIALES ===")
    almacen = AlmacenRecambios()

    for i in range(1, 4):
        nom_pieza = input(f"Recambio {i}: ")
        almacen.agregar_recambio(RecambioIndustrial(nom_pieza))

    print("-------------------------------------------")
    print(f"🏭 Piezas de repuesto registradas en AlmacenRecambios: {len(almacen)} unidades")


if __name__ == "__main__":
    ejecutar_aplicacion()
