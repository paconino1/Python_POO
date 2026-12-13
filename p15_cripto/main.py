from encriptacion.evaluador import EvaluadorHashOT
from enmascarado.mascara import OcultadorHash


def ejecutar_aplicacion():
    print("=== AUDITORÍA CRIPTOGRÁFICA CAN BUS ===")
    clave_raw = input("Introduce la clave Hash de comunicación OT: ")
    print("-------------------------------------------")

    evaluador = EvaluadorHashOT(clave_raw)
    ocultador = OcultadorHash()

    estado = evaluador.evaluar_cumplimiento()
    clave_enmascarada = ocultador.enmascarar(clave_raw)

    print(f"🔐 Hash OT analizado | Estado: {estado} | {clave_enmascarada}")


if __name__ == "__main__":
    ejecutar_aplicacion()
