class TerminalSCADA:
    def __init__(self, id_terminal_in: str, token_secreto: str) -> None:
        self.id_terminal = id_terminal_in
        self.__token_seguridad = token_secreto
        self.__intentos_fallidos = 0

    @property
    def intentos_fallidos(self) -> int:
        return self.__intentos_fallidos

    def validar_acceso(self, token_probado: str) -> bool:
        if self.__intentos_fallidos >= 3:
            return False
        if token_probado == self.__token_seguridad:
            self.__intentos_fallidos = 0
            return True
        self.__intentos_fallidos += 1
        return False
