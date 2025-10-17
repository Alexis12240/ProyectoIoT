import random
from core.abstracciones import Sensor # Importa desde la carpeta 'core'

class SensorTemperatura(Sensor):
    def __init__(self, id_sensor):
        super().__init__(id_sensor, "°C")

    def leer(self):
        return round(random.uniform(18.0, 30.0), 2)

class SensorHumedad(Sensor):
    def __init__(self, id_sensor):
        super().__init__(id_sensor, "%HR")

    def leer(self):
        return round(random.uniform(40.0, 75.0), 2)

class SensorCalidadAire(Sensor):
    def __init__(self, id_sensor):
        super().__init__(id_sensor, "AQI")

    def leer(self):
        return random.randint(20, 150)

class SensorMovimiento(Sensor):
    def __init__(self, id_sensor):
        super().__init__(id_sensor, "Detección")

    def leer(self):
        return random.choice([True, False])
