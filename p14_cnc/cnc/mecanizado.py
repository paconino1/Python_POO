class OperacionCNC:
    def __init__(self, nom_fase: str, tiempo_seg: int) -> None:
        self.nombre = nom_fase
        self.duracion_seg = tiempo_seg


class LoteMecanizado:
    def __init__(self) -> None:
        self.__operaciones: list[OperacionCNC] = []

    @property
    def total_fases(self) -> int:
        return len(self.__operaciones)

    def agregar_operacion(self, operacion_obj: OperacionCNC) -> None:
        self.__operaciones.append(operacion_obj)

    def obtener_tiempo_ciclo(self) -> str:
        total_seg = sum(op.duracion_seg for op in self.__operaciones)
        minutos, segundos = divmod(total_seg, 60)
        return f"{minutos} min {segundos} seg"
