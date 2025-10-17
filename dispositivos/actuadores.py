from core.abstracciones import Actuador # Importa desde la carpeta 'core'

class Luz(Actuador):
    def __init__(self, id_actuador):
        super().__init__(id_actuador)
        self._intensidad = 0

    @property
    def intensidad(self):
        return self._intensidad

    @intensidad.setter
    def intensidad(self, valor):
        self._intensidad = max(0, min(100, valor))
        print(f"LUZ [{self.id}]: Intensidad ajustada a {self._intensidad}%.")

    def activar(self, parametro=100):
        self._estado = "activo"
        self.intensidad = parametro
        print(f"ACTUADOR [{self.id}]: Luz encendida.")

class Ventilador(Actuador):
    def activar(self, parametro=None):
        self._estado = "activo"
        print(f"ACTUADOR [{self.id}]: Ventilador encendido, circulando aire.")

class Alarma(Actuador):
    def activar(self, parametro=None):
        self._estado = "activo"
        print(f"ACTUADOR [{self.id}]: ¡¡¡ALERTA!!! Alarma sonora activada.")
