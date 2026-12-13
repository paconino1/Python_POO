from scada_sys.monitor import MonitorSCADA, ProcesoSCADA


def ejecutar_aplicacion():
    print("=== MONITOR DE SERVIDOR SCADA CRÍTICO ===")
    cpu_opcua = float(input("Carga CPU Servicio Driver OPC-UA (%): "))
    cpu_historian = float(input("Carga CPU Servicio Historian (%): "))
    print("-------------------------------------------")

    monitor = MonitorSCADA()
    monitor.agregar_proceso(ProcesoSCADA(101, cpu_opcua))
    monitor.agregar_proceso(ProcesoSCADA(102, cpu_historian))

    carga_global = monitor.obtener_carga_global()
    print(f"💻 Monitor SCADA | Carga procesador global: {carga_global:.1f}%")


if __name__ == "__main__":
    ejecutar_aplicacion()
