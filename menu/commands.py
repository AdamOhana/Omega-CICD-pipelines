from abc import ABC, abstractmethod

from colour import Color, RGB_equivalence, HSL_equivalence


class OneColorCommand(ABC):
    label: str

    def execute(self, color=None) -> None:
        if not color:
            color = Color(input("What color do you want? "))
        self.run(color)

    @abstractmethod
    def run(self, color) -> None:
        pass


class TwoColorCommand(ABC):
    label: str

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
        ShowRBG().execute(color)
        ShowHSL().execute(color)
        ShowHex().execute(color)
        ShowWeb().execute(color)


class ShowRBG(OneColorCommand):
    label = "Show color RBG representations"

    def run(self, color=None) -> None:
        result = tuple((round(c * 255) for c in color.rgb))
        print(result)


class ShowHSL(OneColorCommand):
    label = "Show color HSL representations"

    def run(self, color=None) -> None:
        hue = color.hue
        sat = color.saturation
        lum = color.luminance
        result = (round(hue * 360), sat * 100, lum * 100)
        print(result)


class ShowHex(OneColorCommand):
    label = "Show color Hex representations"

    def run(self, color=None) -> None:
        print(color.hex)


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
        color.hue += 0.5
        color.hue %= 1
        ShowHSL().execute(color)


class ShowGradient(TwoColorCommand):
    label = "Show Gradient Color"

    def run(self, color1=None, color2=None) -> None:
        grad = list(color1.range_to(color2, 10))
        print(grad)
