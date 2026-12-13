from mantenimiento.incidencia import IncidenciaTecnica


def ejecutar_aplicacion():
    print("=== ORDEN DE MANTENIMIENTO PREDICTIVO ===")
    nom_maquina = input("Nombre de la máquina afectada: ")
    print("-------------------------------------------")

    incidencia = IncidenciaTecnica(nom_maquina)
    print(incidencia.obtener_traza_mantenimiento())


if __name__ == "__main__":
    ejecutar_aplicacion()
