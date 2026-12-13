from coms_opc.drivers import DriverOPCUA, DriverSiemensS7


def ejecutar_aplicacion():
    print("=== INTERFAZ DE COMUNICACIONES INDUSTRIALES ===")
    endpoint = input("Endpoint OPC-UA configurado: ")
    rack = int(input("Rack de PLC: "))
    slot = int(input("Slot: "))
    print("-------------------------------------------")

    driver = DriverSiemensS7(endpoint, rack, slot)
    es_opcua = isinstance(driver, DriverOPCUA)

    print(f"🔌 Driver S7 {driver.endpoint} | ¿Es DriverOPCUA?: {es_opcua}")


if __name__ == "__main__":
    ejecutar_aplicacion()
