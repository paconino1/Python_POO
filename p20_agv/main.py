from agv_transport.orden import EnvioInterplanta


def ejecutar_aplicacion():
    print("=== LOGÍSTICA DE TRANSPORTE AUTOMATIZADO AGC ===")
    coste_base = float(input("Coste base del movimiento (€): "))
    planta_destino = input("Planta industrial de destino: ")
    print("-------------------------------------------")

    envio = EnvioInterplanta(coste_base, planta_destino)
    total = envio.calcular_coste()

    print(
        f"🚚 Transporte AGC hacia {envio.planta_destino} | "
        f"Coste base: {envio.coste_base:.2f}€ | Total: {total:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
