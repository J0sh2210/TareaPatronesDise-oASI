from abc import ABC, abstractmethod

class HouseBuilder(ABC):
    @abstractmethod
    def build_walls(self): pass
    
    @abstractmethod
    def build_roof(self): pass
    
    @abstractmethod
    def get_result(self): pass