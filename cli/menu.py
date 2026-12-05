from cli.commands import OneColorCommand, TwoColorCommand

EXIT_KEY = "0"

class Menu:
    def __init__(self, commands: dict[str, OneColorCommand | TwoColorCommand]) -> None:
        self.commands = commands

    def _print_menu(self) -> None:
        print("========== CHOOSE ACTION ==========")
        for key, command in self.commands.items():
            print(f"{key}: {command.label}")
        print(f"{EXIT_KEY}: Exit")

