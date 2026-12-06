import io

import pytest
from colour import Color
from rich.console import Console

from cli.commands import (
    CheckRGBEquivalence, ShowAllRepresentations,
    ShowHex, show_color,
    ShowWeb, CheckHSLEquivalence,
    ShowComplementaryColor, ShowGradient,
)

# name, rgb, hsl, hex, code
COLORS = [
    ("red", (255, 0, 0), (0, 100, 50), "#ff0000", "48;2;255;0;0"),
    ("blue", (0, 0, 255), (240, 100, 50), "#0000ff", "48;2;0;0;255"),
    ("black", (0, 0, 0), (0, 0, 0), "#000000", "48;2;0;0;0"),
    ("white", (255, 255, 255), (0, 0, 100), "#ffffff", "48;2;255;255;255"),
    ("lightblue", (173, 216, 230), (195, 53, 79), "#add8e6",
     "48;2;173;216;230"),
]
# input, expected output of ShowWeb
WEB_CASES = [
    # colors with an exact CSS name: .web prints the name
    ("red", "red"),
    ("blue", "blue"),
    ("black", "black"),
    ("white", "white"),
    ("lightblue", "lightblue"),
    ("#ff0000", "red"),  # a hex input still resolves to its name
    # colors with no CSS name: .web falls back to hex
    ("#123456", "#123456"),
    ("#abcdef", "#abcdef"),
    ("#010203", "#010203"),
]

ARGS = "name, rgb, hsl, hex_code, code"
IDS = [c[0] for c in COLORS]


def make_console():
    buffer = io.StringIO()
    console = Console(file=buffer, force_terminal=True,
                      color_system="truecolor")
    return console, buffer


@pytest.mark.parametrize(ARGS, COLORS, ids=IDS)
def test_show_color(name, rgb, hsl, hex_code, code):
    console, buffer = make_console()
    show_color(console, Color(name), "")
    assert code in buffer.getvalue()


@pytest.mark.parametrize(ARGS, COLORS, ids=IDS)
def test_one_color_execute(monkeypatch, capsys, name, rgb, hsl, hex_code,
                           code):
    monkeypatch.setattr("builtins.input", lambda _: name)
    ShowHex().execute()
    assert capsys.readouterr().out.strip() == hex_code


@pytest.mark.parametrize(ARGS, COLORS, ids=IDS)
def test_two_colors_execute(monkeypatch, capsys, name, rgb, hsl, hex_code,
                            code):
    answers = iter([name, hex_code])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    CheckRGBEquivalence().execute()
    assert capsys.readouterr().out.strip() == "True"


@pytest.mark.parametrize(ARGS, COLORS, ids=IDS)
def test_show_all_rep(capsys, name, rgb, hsl, hex_code, code):
    ShowAllRepresentations().execute(Color(name))
    output = capsys.readouterr().out
    assert str(rgb) in output
    assert str(hsl) in output
    assert hex_code in output


@pytest.mark.parametrize(
    "color_input, expected",
    WEB_CASES
)
def test_show_web(capsys, color_input, expected):
    ShowWeb().run(Color(color_input))
    assert capsys.readouterr().out.strip().lower() == expected


# color1, color2, expected RGB equality, expected HSL equality
EQUALITY_CASES = [
    (Color("red"), Color("#ff0000"), True, True),
    (Color("#f00"), Color("#ff0000"), True, True),
    (Color("blue"), Color("blue"), True, True),
    (Color("lightblue"), Color("#add8e6"), True, True),
    (Color("red"), Color("blue"), False, False),
    (Color("blue"), Color("red"), False, False),
    (Color("black"), Color("white"), False, False),
    (Color("#ff0000"), Color("#fe0000"), False, False),
    # RGB equal, HSL not: hue is meaningless for black, white, gray
    (Color(hsl=(0.0, 0, 0)), Color(hsl=(0.5, 0, 0)), True, False),
    (Color(hsl=(0.0, 0, 1)), Color(hsl=(0.5, 0, 1)), True, False),
    (Color(hsl=(0.0, 0, 0.5)), Color(hsl=(0.7, 0, 0.5)), True, False),
]


@pytest.mark.parametrize(
    "color1, color2, expected_rgb, expected_hsl",
    EQUALITY_CASES
)
def test_rgb_equality(capsys, color1, color2, expected_rgb, expected_hsl):
    CheckRGBEquivalence().execute(color1, color2)
    assert capsys.readouterr().out.strip() == str(expected_rgb)


@pytest.mark.parametrize(
    "color1, color2, expected_rgb, expected_hsl",
    EQUALITY_CASES
)
def test_hsl_equality(capsys, color1, color2, expected_rgb, expected_hsl):
    CheckHSLEquivalence().execute(color1, color2)
    assert capsys.readouterr().out.strip() == str(expected_hsl)


# color, expected rich code for its complement
COMPLEMENT_CASES = [
    (Color(hsl=(0.0, 1, 0.5)), "48;2;0;255;255"),  # red     -> cyan
    (Color(hsl=(1 / 6, 1, 0.5)), "48;2;0;0;255"),  # yellow  -> blue
    (Color(hsl=(1 / 3, 1, 0.5)), "48;2;255;0;255"),  # lime    -> magenta
    (Color(hsl=(0.5, 1, 0.5)), "48;2;255;0;0"),  # cyan    -> red
    (Color(hsl=(2 / 3, 1, 0.5)), "48;2;255;255;0"),  # blue    -> yellow
    (Color(hsl=(5 / 6, 1, 0.5)), "48;2;0;255;0"),  # magenta -> lime
    (Color(hsl=(0.25, 0.6, 0.4)), "48;2;102;41;163"),  # mixed, non-primary
    (Color(hsl=(0.9, 1, 0.5)), "48;2;0;255;102"),  # wraps past 1.0
    (Color(hsl=(0.1, 0.5, 0.5)), "48;2;64;115;191"),  # wraps the other way
]


@pytest.mark.parametrize(
    "color, complementary",
    COMPLEMENT_CASES
)
def test_complement_swatch(monkeypatch, color, complementary):
    console, buffer = make_console()
    monkeypatch.setattr(ShowComplementaryColor,
                        "console", console)
    ShowComplementaryColor().run(color)
    assert complementary in buffer.getvalue()


@pytest.mark.parametrize(
    "color1, color2, expected_rgb, expected_hsl",
    EQUALITY_CASES
)
def test_gradient_count(monkeypatch, color1, color2,
                        expected_rgb, expected_hsl):
    console, buffer = make_console()
    monkeypatch.setattr(ShowGradient, "console", console)
    ShowGradient().run(color1, color2)
    assert buffer.getvalue().count("48;2;") == 20
