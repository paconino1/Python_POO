from evaluador_oee.calculo import EvaluadorOEE
from oee_data.metricas import FactorOEE


def ejecutar_aplicacion():
    print("=== CALCULADORA OEE (EFICIENCIA GENERAL DE LOS EQUIPOS) ===")
    disp = float(input("Factor Disponibilidad (0.0 a 1.0): "))
    rend = float(input("Factor Rendimiento (0.0 a 1.0): "))
    cal = float(input("Factor Calidad (0.0 a 1.0): "))
    print("-------------------------------------------")

    factor = FactorOEE(disp, rend, cal)
    evaluador = EvaluadorOEE()
    oee_pct = evaluador.calcular_oee_porcentaje(factor)

    print(f"📊 [MÉTRICA OT] Eficiencia Global de Planta OEE: {oee_pct:.2f}%")


if __name__ == "__main__":
    ejecutar_aplicacion()
