import abc
import random

class Sensor(abc.ABC):
    """
    Define la estructura base para cualquier sensor.
    Establece los métodos y atributos que toda clase hija debe tener.
    """
    _total_sensores = 0

    def __init__(self, id_sensor, unidad):
        self.id = id_sensor
        self.unidad = unidad
        Sensor._total_sensores += 1
        print(f"INFO: Nuevo sensor '{self.id}' inicializado.")

    @abc.abstractmethod
    def leer(self):
        pass

    def calibrar(self):
        print(f"SENSOR [{self.id}]: Iniciando calibración estándar...")
        return True

    @classmethod
    def obtener_total_sensores(cls):
        return cls._total_sensores

    @staticmethod
    def convertir_c_a_f(celsius):
        return (celsius * 9/5) + 32

class Actuador(abc.ABC):
    """
    Define la estructura base para cualquier actuador.
    """
    def __init__(self, id_actuador):
        self.id = id_actuador
        self._estado = "inactivo"

    @property
    def estado(self):
        return self._estado

    @abc.abstractmethod
    def activar(self, parametro=None):
        pass

    def desactivar(self):
        self._estado = "inactivo"
        print(f"ACTUADOR [{self.id}]: Desactivado.")
