from abc import ABC, abstractmethod


class OldSystem:
    def legacy_request(self):
        return "Respuesta en formato XML antiguo"

class Target(ABC):
    @abstractmethod
    def request(self): pass

class Adapter(Target):
    def __init__(self, old_system):
        self.old_system = old_system

    def request(self):
        # Traduce la llamada del sistema nuevo al antiguo
        result = self.old_system.legacy_request()
        return f"Adapter: (Traducido a JSON) {result}"