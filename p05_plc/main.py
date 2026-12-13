from automatizacion.plc import ControladorPLC
from red.seguridad_ot import ValidadorRedOT


def ejecutar_aplicacion():
    print("=== VALIDACIÓN DE AUTOMÁTICAS PLC OT ===")
    id_plc = input("Identificador del PLC: ")
    ip_cfg = input("Dirección IP asignada al controlador: ")
    print("-------------------------------------------")

    plc = ControladorPLC(id_plc, ip_cfg)
    validador = ValidadorRedOT()

    if validador.es_ip_valida(plc.ip_control):
        print(f"📟 [AUTOMATIZACIÓN] Controlador {plc.id_plc} validado en subred OT.")
    else:
        print(f"❌ [AUTOMATIZACIÓN] Controlador {plc.id_plc} fuera de subred OT.")


if __name__ == "__main__":
    ejecutar_aplicacion()
