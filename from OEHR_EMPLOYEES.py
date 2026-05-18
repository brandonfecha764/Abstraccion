#from OEHR_EMPLOYEES
from abc import ABC, abstractmethod

class Empleado(ABC):

    @abstractmethod
    def calcular_sueldo(self):
        pass

class EmpleadoPorHora(Empleado):

    def __init__(self, horas_trabajadas, pago_por_hora):
        self.horas_trabajadas = horas_trabajadas
        self.pago_por_hora = pago_por_hora

    def calcular_sueldo(self):
        return self.horas_trabajadas * self.pago_por_hora


class EmpleadoFijo(Empleado):

    def __init__(self, sueldo_mensual):
        self.sueldo_mensual = sueldo_mensual

    def calcular_sueldo(self):
        return self.sueldo_mensual


empleado1 = EmpleadoPorHora(40, 2000)
empleado2 = EmpleadoFijo(120000)


print("Sueldo empleado por hora:", empleado1.calcular_sueldo())
print("Sueldo empleado fijo:", empleado2.calcular_sueldo())