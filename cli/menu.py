from cli.commands import OneColorCommand, TwoColorCommand

EXIT_KEY = "0"

class Menu:
    def __init__(self, commands: dict[str, OneColorCommand | TwoColorCommand]) -> None:
        self.commands = commands

