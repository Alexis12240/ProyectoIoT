# Importa las clases abstractas para comprobaciones de tipo
from core.abstracciones import Sensor, Actuador
# Importa las clases concretas desde la carpeta 'dispositivos'
from dispositivos.sensores import SensorTemperatura, SensorHumedad, SensorCalidadAire, SensorMovimiento
from dispositivos.actuadores import Luz, Ventilador, Alarma

def ejecutar_simulacion():
    print("--- INICIANDO SISTEMA DE MONITOREO AMBIENTAL IoT ---")

    dispositivos = [
        SensorTemperatura("TEMP-SALA"),
        SensorHumedad("HUM-SALA"),
        SensorCalidadAire("AQI-EXTERIOR"),
        SensorMovimiento("MOV-ENTRADA"),
        Luz("LUZ-SALA"),
        Ventilador("VENT-HABITACION"),
        Alarma("ALR-PRINCIPAL")
    ]
    print("\n--- Dispositivos Creados ---\n")

    lecturas_obtenidas = []
    actuadores_activados = []

    print("--- RECORRIENDO DISPOSITIVOS Y APLICANDO POLIMORFISMO ---")
    for dispositivo in dispositivos:
        print(f"Operando dispositivo: {dispositivo.id}")
        if isinstance(dispositivo, Sensor):
            lectura = dispositivo.leer()
            lecturas_obtenidas.append(f"  - [{dispositivo.id}]: {lectura} {dispositivo.unidad}")
            if isinstance(dispositivo, SensorTemperatura):
                temp_f = Sensor.convertir_c_a_f(lectura)
                lecturas_obtenidas.append(f"    -> (Equivale a {temp_f:.2f} °F)")
        elif isinstance(dispositivo, Actuador):
            dispositivo.activar()
            actuadores_activados.append(f"  - [{dispositivo.id}] estado: {dispositivo.estado}")

    print("\n\n--- REPORTE FINAL DE LA SIMULACIÓN ---")
    total_s = Sensor.obtener_total_sensores()
    print(f"1. Número total de sensores creados: {total_s}")
    print("\n2. Resultados de las lecturas:")
    for res in lecturas_obtenidas:
        print(res)
    print("\n3. Actuadores que fueron activados:")
    for res in actuadores_activados:
        print(res)
    print("--- FIN DEL REPORTE ---")

if __name__ == "__main__":
    ejecutar_simulacion()
