from mqtt.mensaje import MensajeMQTT
from parsers.mqtt_parser import ParserMQTT


def ejecutar_aplicacion():
    print("=== PARSER DE PROTOCOLOS IIOT MQTT ===")
    cadena_trama = input("Introduce la trama recibida (TOPIC=PAYLOAD): ")
    print("-------------------------------------------")

    parser = ParserMQTT()
    topic, payload = parser.parsear_trama(cadena_trama)
    mensaje = MensajeMQTT(topic, payload)

    print(f"📡 [MQTT PARSED] Topic: {mensaje.topic} | Payload: {mensaje.payload}")


if __name__ == "__main__":
    ejecutar_aplicacion()
