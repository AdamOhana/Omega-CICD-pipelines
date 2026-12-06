# Color Palette Tool

A command-line tool that shows a color in several representations,
its complement, and a gradient between two colors.

## Features

- Show RGB, HSL, hex, and web names
- Complementary color with a small sample in the terminal
- Gradient between two colors
- RGB and HSL equality checks

## Requirements

- Python 3.13

## Installation

```bash
git clone https://github.com/AdamOhana/Omega-CICD-pipelines.git
cd Omega-CICD-pipelines
python -m venv venv
venv\Scripts\activate        # Windows
python -m pip install -r requirements.txt
```

## Usage

The app prints colored blocks in the terminal, so it must run in a real terminal. There are two ways to do that:

Either: in the terminal.
```bash
python main.py
```

Or: With PyCharm's Run button

PyCharm's Run window is not a real terminal by default, so the colors won't show. Enable it once:
1. Open Run -> Edit Configurations and select main.py.
2. Click Modify options and tick Emulate terminal in output console.
3. Click Apply, then run with the green button.

Pick an option from the menu and type a color name or hex code.

## Tests and lint

```bash
python -m pip install -r requirements-dev.txt
python -m flake8 .
python -m pytest -v
```

## CI pipeline

GitHub Actions runs on every push to main: restore, lint (flake8),
unit tests (pytest).
