from celula.pale import PalePaletizador
from embalaje.caja import CajaEstandar


def ejecutar_aplicacion():
    print("=== CÉLULA ROBOTIZADA DE PALETIZADO ===")
    pale = PalePaletizador()

    for i in range(1, 3):
        peso = float(input(f"Peso de la Caja {i} (kg): "))
        pale.agregar_caja(CajaEstandar(f"CAJA-{i:02d}", peso))

    print("-------------------------------------------")
    peso_total = pale.calcular_peso_total_kg()
    print(
        f"📦 Palé Célula ROB-01 | {pale.total_cajas} Cajas apiladas | "
        f"Peso Total: {peso_total:.2f} kg"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
