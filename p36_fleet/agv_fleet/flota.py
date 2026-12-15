class RobotAGV:
    def __init__(self, id_agv_in: str):
        self.id_agv = id_agv_in


class GestorFlotaAGV:
    def __init__(self):
        self.__agvs: list[RobotAGV] = []

    def agregar_agv(self, robot_obj: RobotAGV):
        self.__agvs.append(robot_obj)

    def contar_unidades_activas(self):
        return len(self.__agvs)
