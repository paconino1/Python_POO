from fabricacion.impresora import TrabajoImpresion3D
from tiempo.estimador import EstimadorImpresion


def ejecutar_aplicacion():
    print("=== FABRICACIÓN ADITIVA IMPRESIÓN 3D ===")
    id_pieza = input("Identificador de la pieza CAD: ")
    num_capas = int(input("Número total de capas G-Code: "))
    print("-------------------------------------------")

    trabajo = TrabajoImpresion3D(id_pieza, num_capas)
    estimador = EstimadorImpresion()

    material_g = trabajo.calcular_material_g()
    tiempo_min = estimador.calcular_tiempo_min(trabajo)

    print(
        f"🖨️ Pieza {trabajo.id_pieza} | Material: {material_g:.1f}g filamento | "
        f"Tiempo estimado: {tiempo_min:.1f} min"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
