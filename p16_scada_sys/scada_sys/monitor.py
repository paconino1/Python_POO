class ProcesoSCADA:
    def __init__(self, pid_in: int, consumo_cpu: float):
        self.pid = pid_in
        self.cpu_pct = consumo_cpu


class MonitorSCADA:
    def __init__(self):
        self.__procesos: list[ProcesoSCADA] = []

    def agregar_proceso(self, proceso_obj: ProcesoSCADA):
        self.__procesos.append(proceso_obj)

    def obtener_carga_global(self):
        return sum(proceso.cpu_pct for proceso in self.__procesos)
