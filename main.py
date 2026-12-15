from cli.commands import (
    CheckHSLEquivalence,
    CheckRGBEquivalence,
    ShowAllRepresentations,
    ShowComplementaryColor,
    ShowGradient,
    ShowHSL,
    ShowHex,
    ShowRGB,
    ShowWeb,
)
from cli.menu import Menu

menu = Menu({
    "1": ShowAllRepresentations(),
    "2": ShowRGB(),
    "3": ShowHSL(),
    "4": ShowHex(),
    "5": ShowWeb(),
    "6": CheckRGBEquivalence(),
    "7": CheckHSLEquivalence(),
    "8": ShowComplementaryColor(),
    "9": ShowGradient(),
})

if __name__ == "__main__":
    menu.run()
