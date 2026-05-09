from abc import ABC, abstractmethod

class Courier(ABC):
    @abstractmethod
    def create_transport(self):
        pass

    def deliver(self):
        transport = self.create_transport()
        return transport.operation()

class LandCourier(Courier):
    def create_transport(self):
        return Truck()

class SeaCourier(Courier):
    def create_transport(self):
        return Ship()

class Truck:
    def operation(self): return "Entrega por tierra en caja cerrada."

class Ship:
    def operation(self): return "Entrega por mar en contenedor."