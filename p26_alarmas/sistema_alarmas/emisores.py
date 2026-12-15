from abc import ABC, abstractmethod


class AlarmaPlanta(ABC):
    def __init__(self, zona_codigo: str):
        self.id_zona = zona_codigo

    @abstractmethod
    def disparar(self):
        pass


class SirenaFisica(AlarmaPlanta):
    def disparar(self):
        return f"🚨 Sirena Física ZONA {self.id_zona} Activada"


class NotificacionSCADA(AlarmaPlanta):
    def disparar(self):
        return "💻 SCADA Evento Registrado"
