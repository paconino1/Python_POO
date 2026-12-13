from abc import ABC, abstractmethod


class AlarmaPlanta(ABC):
    def __init__(self, zona_codigo: str) -> None:
        self.id_zona = zona_codigo

    @abstractmethod
    def disparar(self) -> str:
        pass


class SirenaFisica(AlarmaPlanta):
    def disparar(self) -> str:
        return f"🚨 Sirena Física ZONA {self.id_zona} Activada"


class NotificacionSCADA(AlarmaPlanta):
    def disparar(self) -> str:
        return "💻 SCADA Evento Registrado"
