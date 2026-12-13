class ConversorVariador:
    @staticmethod
    def hz_a_rpm(frecuencia_hz: float, num_pares_polos: int = 2) -> float:
        if num_pares_polos <= 0:
            raise ValueError("El número de pares de polos debe ser mayor que cero.")
        return (60.0 * frecuencia_hz) / num_pares_polos
