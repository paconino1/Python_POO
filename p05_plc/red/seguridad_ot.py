class ValidadorRedOT:
    def es_ip_valida(self, direccion_ip: str) -> bool:
        return direccion_ip.startswith("192.168.10.")
