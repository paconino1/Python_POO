from piezas.ensamblaje import EnsamblajeCAD


def ejecutar_aplicacion():
    print("=== GESTIÓN DE CICLO DE VIDA DE PRODUCTO (PLM) ===")
    nom_archivo = input("Nombre del archivo de diseño CAD: ")
    formato = input("Formato del modelo 3D: ")
    num_piezas = int(input("Número de piezas componentes integradas: "))
    print("-------------------------------------------")

    ensamblaje = EnsamblajeCAD(nom_archivo, formato, num_piezas)
    print(ensamblaje.obtener_ficha_plm())


if __name__ == "__main__":
    ejecutar_aplicacion()
