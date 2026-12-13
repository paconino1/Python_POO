from agv_unit.robot_agv import RobotAGVUnit
from estacion_carga.dock import EstacionRecargaAGV


def ejecutar_aplicacion():
    print("=== ESTACIÓN DE RECARGA AUTOMÁTICA AGV ===")
    nom_estacion = input("Nombre de la estación de carga: ")
    num_agvs = int(input("AGVs acoplados en proceso de recarga: "))
    print("-------------------------------------------")

    estacion = EstacionRecargaAGV(nom_estacion)
    for i in range(1, num_agvs + 1):
        estacion.acoplar_agv(RobotAGVUnit(f"AGV-{i:02d}", 50.0))

    print(
        f"⚡ Estación {estacion.nombre_estacion} | "
        f"Slots de recarga ocupados: {estacion.slots_ocupados}/{estacion.capacidad_max}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
