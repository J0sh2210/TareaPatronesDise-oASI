from abc import ABC, abstractmethod


class Device(ABC): # Implementación
    @abstractmethod
    def set_volume(self, percent): pass

class TV(Device):
    def set_volume(self, percent): print(f"TV volumen a {percent}%")

class RemoteControl: # Abstracción
    def __init__(self, device):
        self.device = device

    def volume_up(self):
        self.device.set_volume(50)