from abc import ABC, abstractmethod

from colour import Color, RGB_equivalence, HSL_equivalence
from rich.console import Console


def show_color(console: Console, color: Color, end: str) -> None:
    console.print("  ", style=f"on {color.hex_l}", end=end)


class OneColorCommand(ABC):
    label: str
    console: Console = Console()

    def execute(self, color=None) -> None:
        if not color:
            color = Color(input("What color do you want? "))
        self.run(color)

    @abstractmethod
    def run(self, color) -> None:
        pass


class TwoColorCommand(ABC):
    label: str
    console: Console = Console()

    def execute(self, color1=None, color2=None) -> None:
        if not color1:
            color1 = Color(input("What color do you want? "))
        if not color2:
            color2 = Color(input("What color do you want? "))
        self.run(color1, color2)

    @abstractmethod
    def run(self, color1, color2) -> None:
        pass


class ShowAllRepresentations(OneColorCommand):
    label = "Show All Representations"

    def run(self, color=None) -> None:
        ShowRGB().execute(color)
        ShowHSL().execute(color)
        ShowHex().execute(color)
        ShowWeb().execute(color)
        show_color(self.console, color, '\n')


class ShowRGB(OneColorCommand):
    label = "Show color RGB representations"

    def run(self, color=None) -> None:
        result = tuple((round(c * 255) for c in color.rgb))
        print(result)


class ShowHSL(OneColorCommand):
    label = "Show color HSL representations"

    def run(self, color=None) -> None:
        hue = color.hue
        sat = color.saturation
        lum = color.luminance
        result = (round(hue * 360), round(sat * 100), round(lum * 100))
        print(result)


class ShowHex(OneColorCommand):
    label = "Show color Hex representations"

    def run(self, color=None) -> None:
        print(color.hex_l)


class ShowWeb(OneColorCommand):
    label = "Show color web representations (if it exists)"

    def run(self, color=None) -> None:
        print(color.web)


class CheckRGBEquivalence(TwoColorCommand):
    label = "Check RGB Equivalence"

    def run(self, color1=None, color2=None) -> None:
        c1 = Color(color1, equality=RGB_equivalence)
        c2 = Color(color2, equality=RGB_equivalence)
        print(c1 == c2)


class CheckHSLEquivalence(TwoColorCommand):
    label = "Check HSL Equivalence"

    def run(self, color1=None, color2=None) -> None:
        c1 = Color(color1, equality=HSL_equivalence)
        c2 = Color(color2, equality=HSL_equivalence)
        print(c1 == c2)


class ShowComplementaryColor(OneColorCommand):
    label = "Show Complementary Color"

    def run(self, color=None) -> None:
        copy = Color(color)
        copy.hue += 0.5
        copy.hue %= 1
        show_color(self.console, copy, '\n')
        ShowHSL().execute(copy)


class ShowGradient(TwoColorCommand):
    label = "Show Gradient Color"

    def run(self, color1=None, color2=None) -> None:
        grad = list(color1.range_to(color2, 15))
        for c in grad:
            show_color(self.console, Color(c), "")
        print("")
