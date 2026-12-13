from ciberseguridad.terminal import TerminalSCADA


def ejecutar_aplicacion():
    print("=== CONSOLA CIBERSEGURIDAD SCADA OT ===")
    terminal = TerminalSCADA("HMI-SUBESTACION", "SCADA-AUTH-2026")
    token_probado = input("Introduce Token de Acceso para el Terminal HMI: ")
    print("-------------------------------------------")

    if terminal.validar_acceso(token_probado):
        print(f"🔓 [ACCESO CONCEDIDO SCADA] Terminal: {terminal.id_terminal}")
    else:
        print(
            f"🔒 [ACCESO DENEGADO SCADA] Intentos fallidos: "
            f"{terminal.intentos_fallidos}/3 | Terminal: {terminal.id_terminal}"
        )


if __name__ == "__main__":
    ejecutar_aplicacion()
