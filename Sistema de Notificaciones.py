#Sistema de Notificaciones

from abc import ABC, abstractmethod

class Notificacion(ABC):

    @abstractmethod
    def enviar(self, mensaje):
        pass


class Email(Notificacion):

    def enviar(self, mensaje):
        return f"Enviando Email: {mensaje}"


class SMS(Notificacion):

    def enviar(self, mensaje):
        return f"Enviando SMS: {mensaje}"


email = Email()
sms = SMS()

print(email.enviar("Ola por correo"))
print(sms.enviar("Ohla por msj"))
