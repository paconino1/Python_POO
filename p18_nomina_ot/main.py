from rrhh_ot.personal import IngenieroRobotica


def ejecutar_aplicacion():
    print("=== RECURSOS HUMANOS DE INGENIERÍA ===")
    nombre = input("Nombre del especialista: ")
    salario_base = float(input("Sueldo base contractual (€): "))
    lenguaje = input("Lenguaje de programación de robots: ")
    print("-------------------------------------------")

    ingeniero = IngenieroRobotica(nombre, salario_base, lenguaje)
    sueldo_final = ingeniero.calcular_sueldo()

    print(
        f"💼 Ing. {ingeniero.nombre} ({ingeniero.lenguaje_robot}) | "
        f"Sueldo Final: {sueldo_final:.2f}€"
    )


if __name__ == "__main__":
    ejecutar_aplicacion()
