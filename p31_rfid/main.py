from rfid.tag import EtiquetaRFID
from validacion_ot.lectura import ValidadorRFID


def ejecutar_aplicacion():
    print("=== SISTEMA DE LECTURA RFID INDUSTRIAL ===")
    epc_1 = input("Código EPC Etiqueta 1: ")
    epc_2 = input("Código EPC Etiqueta 2: ")
    print("-------------------------------------------")

    tag_1 = EtiquetaRFID(epc_1)
    tag_2 = EtiquetaRFID(epc_2)
    validador = ValidadorRFID()

    coincide = validador.comprobar_coincidencia(tag_1, tag_2)
    print(f"🏷️ ¿Etiqueta 1 es idéntica a Etiqueta 2?: {coincide}")


if __name__ == "__main__":
    ejecutar_aplicacion()
