from abc import ABC, abstractmethod


class FileSystemComponent(ABC):
    @abstractmethod
    def get_size(self): pass

class File(FileSystemComponent):
    def __init__(self, size): self.size = size
    def get_size(self): return self.size

class Directory(FileSystemComponent):
    def __init__(self):
        self.children = []

    def add(self, component): self.children.append(component)

    def get_size(self):
        return sum(child.get_size() for child in self.children)