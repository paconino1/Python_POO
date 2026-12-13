import re


class EvaluadorHashOT:
    def __init__(self, key_original: str) -> None:
        self.__hash_key = key_original

    def evaluar_cumplimiento(self) -> str:
        if re.fullmatch(r"[A-Za-z0-9]{12,}", self.__hash_key):
            return "CUMPLE"
        return "NO_CUMPLE"
