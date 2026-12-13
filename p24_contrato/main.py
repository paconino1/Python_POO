from contratos_ot.mantenimiento import ContratoAnualOT


def ejecutar_aplicacion():
    print("=== GESTIÓN DE CONTRATOS DE MANTENIMIENTO ===")
    cliente = input("Nombre de la planta cliente: ")
    horas = int(input("Horas anuales de soporte contratadas: "))
    tarifa = float(input("Precio por hora de técnico (€): "))
    print("-------------------------------------------")

    contrato = ContratoAnualOT(cliente, horas, tarifa)
    total = contrato.calcular_factura_anual()

    print(
        f"🏢 Contrato Anual {contrato.cliente} | "
        f"{contrato.horas_contratadas} Horas | Total: {total:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
