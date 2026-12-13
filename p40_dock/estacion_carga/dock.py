from agv_unit.robot_agv import RobotAGVUnit


class EstacionRecargaAGV:
    def __init__(self, nom_estacion: str, cap_max_slots: int = 8) -> None:
        self.nombre_estacion = nom_estacion
        self.capacidad_max = cap_max_slots
        self.__acoplados: list[RobotAGVUnit] = []

    @property
    def slots_ocupados(self) -> int:
        return len(self.__acoplados)

    def acoplar_agv(self, robot_unidad: RobotAGVUnit) -> bool:
        if len(self.__acoplados) >= self.capacidad_max:
            return False
        self.__acoplados.append(robot_unidad)
        return True
