from unidades.frecuencia import FrecuenciaMotor
from variadores.calculo import ConversorVariador


def ejecutar_aplicacion():
    print("=== CALCULADORA VARIADOR DE FRECUENCIA ===")
    valor_hz = float(input("Frecuencia consignada en variador (Hz): "))
    pares_polos = int(input("Pares de polos del motor asíncrono: "))
    print("-------------------------------------------")

    frecuencia = FrecuenciaMotor(valor_hz)
    rpm = ConversorVariador.hz_a_rpm(frecuencia.hz, pares_polos)

    print(f"🔄 Conversión Variador: {frecuencia.hz} Hz = {rpm:.2f} RPM")


if __name__ == "__main__":
    ejecutar_aplicacion()
