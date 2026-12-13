from agv_fleet.flota import GestorFlotaAGV, RobotAGV


def ejecutar_aplicacion():
    print("=== CONTROL CENTRALIZADO DE FLOTA AGV ===")
    gestor = GestorFlotaAGV()

    for i in range(1, 3):
        id_agv = input(f"Identificador del AGV {i}: ")
        gestor.agregar_agv(RobotAGV(id_agv))

    print("-------------------------------------------")
    activas = gestor.contar_unidades_activas()
    print(f"🚖 GestorFlotaAGV | Unidades operativas activas en planta: {activas} unidades")


if __name__ == "__main__":
    ejecutar_aplicacion()
