import re


class ParserMQTT:
    def parsear_trama(self, cadena_trama: str) -> tuple[str, float]:
        coincidencia = re.match(
            r"^\s*([^=]+?)\s*=\s*([-+]?\d+(?:\.\d+)?)\s*$", cadena_trama
        )
        if not coincidencia:
            raise ValueError("Formato de trama MQTT inválido. Use TOPIC=PAYLOAD.")
        topic = coincidencia.group(1)
        payload = float(coincidencia.group(2))
        return topic, payload
