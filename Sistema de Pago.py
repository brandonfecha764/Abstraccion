#Sistema de Pago
from abc import ABC, abstractmethod

# Ejercicio 2: Sistema de Pago

class Pago(ABC):

    @abstractmethod
    def procesar_pago(self, monto):
        pass


class TarjetaCredito(Pago):

    def procesar_pago(self, monto):
        return f"Pago de {monto} pesos realizado con Tarjeta de Crédito."


class PayPal(Pago):

    def procesar_pago(self, monto):
        return f"Pago de {monto} pesos y realizado con Mercado Pete."


pago1 = TarjetaCredito()
pago2 = PayPal()

print(pago1.procesar_pago(1500))
print(pago2.procesar_pago(2300))