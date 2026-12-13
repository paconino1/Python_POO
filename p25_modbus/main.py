from protocolos.modbus import ModbusTCP


def ejecutar_aplicacion():
    print("=== COMUNICACIONES MODBUS TCP INDUSTRIAL ===")
    ip_esclavo = input("Dirección IP del equipo esclavo: ")
    orden_cmd = input("Comando de control a enviar: ")
    print("-------------------------------------------")

    dispositivo = ModbusTCP(ip_esclavo)
    print(dispositivo.enviar_comando(orden_cmd))


if __name__ == "__main__":
    ejecutar_aplicacion()
