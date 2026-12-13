class CeldaRobotizadaInfo:
    def __init__(self, nom_celda: str, direccion_ip: str) -> None:
        self.nombre = nom_celda
        self.ip_controlador = direccion_ip

    def __str__(self) -> str:
        return f"Celda {self.nombre} ({self.ip_controlador})"

    def __repr__(self) -> str:
        return (
            f"CeldaRobotizadaInfo(nombre='{self.nombre}', "
            f"ip_controlador='{self.ip_controlador}')"
        )
