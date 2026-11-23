from navegacion.autonomia import CalculadorAutonomia
from robotica.amr import RobotAMR

def ejecutar_aplicacion():
  print("=== AUTONOMÍA ROBOT AMR LOGÍSTICA ===")
  pct_actual = float(input("Porcentaje de batería (%): "))
  print("-------------------------------------------")

  calculador = CalculadorAutonomia()
  robot = RobotAMR("AMR-LOG-04", pct_actual)

  metros_restantes = calculador.estimar_distancia_m(robot.bateria_pct)

  print(f"🤖 Robot {robot.id_robot} | Carga: {pct_actual}% | Autonomía estimada: {metros_restantes:.2f} metros")

if __name__ == "__main__":
  ejecutar_aplicacion()