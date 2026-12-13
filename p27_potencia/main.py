from electromecanica.motor import MotorTrifasico
from evaluadores.comparador import ComparadorElectrico


def ejecutar_aplicacion():
    print("=== COMPARADOR DE MÁQUINAS ELÉCTRICAS ===")
    kw_a = float(input("Potencia Motor A (kW): "))
    kw_b = float(input("Potencia Motor B (kW): "))
    print("-------------------------------------------")

    motor_a = MotorTrifasico("Motor A", kw_a)
    motor_b = MotorTrifasico("Motor B", kw_b)
    comparador = ComparadorElectrico()

    es_mayor = comparador.es_mayor_potencia(motor_a, motor_b)
    print(
        f"⚙️ ¿Es Motor A ({motor_a.potencia_kw}kW) mayor que "
        f"Motor B ({motor_b.potencia_kw}kW)?: {es_mayor}"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
