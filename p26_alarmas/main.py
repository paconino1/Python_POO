from sistema_alarmas.emisores import AlarmaPlanta, NotificacionSCADA, SirenaFisica


def ejecutar_aplicacion():
    print("=== SISTEMA INTEGRADO DE ALARMAS DE PLANTA ===")
    id_zona = input("Identificador de la Zona Industrial: ")
    print("-------------------------------------------")

    alarmas: list[AlarmaPlanta] = [
        SirenaFisica(id_zona),
        NotificacionSCADA(id_zona),
    ]
    resultados = [alarma.disparar() for alarma in alarmas]
    print(" | ".join(resultados))


if __name__ == "__main__":
    ejecutar_aplicacion()
