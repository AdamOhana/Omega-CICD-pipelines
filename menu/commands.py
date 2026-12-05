from abc import ABC

from colour import Color


class Command(ABC):
    label: str

    def execute(self):
        pass

