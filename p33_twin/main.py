from robot_twin.ensamblaje import RobotIndustrialTwin


def ejecutar_aplicacion():
    print("=== GEMELO DIGITAL DE ROBOT INDUSTRIAL ===")
    nom_robot = input("Nombre del Robot Industrial: ")
    mod_servo = input("Modelo del Servomotor de Base: ")
    valor_torque = float(input("Par del Servomotor (Nm): "))
    print("-------------------------------------------")

    robot = RobotIndustrialTwin(nom_robot, mod_servo, valor_torque)
    print(
        f"🤖 Robot: {robot.nombre} | Servomotor integrado: "
        f"{robot.servo_principal.modelo} a {robot.servo_principal.torque_nm} Nm"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
