from abc import ABC

from colour import Color


class Command(ABC):
    label: str

    def execute(self):
        pass



class ShowRBG(Command):
    label = "Show RBG"
    def execute(self, color=None) -> None:
        if not color:
            color = Color(input("What color do you want? "))
        print(color.rgb)

class ShowHSL(Command):
    label = "Show HSL"
    def execute(self, color=None) -> None:
        if not color:
            color = Color(input("What color do you want? "))
        print(color.hsl)