class CeldaRobotizadaInfo:
    def __init__(self, nom_celda: str, direccion_ip: str):
        self.nombre = nom_celda
        self.ip_controlador = direccion_ip

    def __str__(self):
        return f"Celda {self.nombre} ({self.ip_controlador})"

    def __repr__(self):
        return (
            f"CeldaRobotizadaInfo(nombre='{self.nombre}', "
            f"ip_controlador='{self.ip_controlador}')"
        )
