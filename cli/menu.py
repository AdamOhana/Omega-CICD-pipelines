from cli.commands import OneColorCommand, TwoColorCommand

EXIT_KEY = "0"


class Menu:
    def __init__(
            self,
            commands: dict[str, OneColorCommand | TwoColorCommand],
    ) -> None:
        self.commands = commands

    def _print_menu(self) -> None:
        print("========== CHOOSE ACTION ==========")
        for key, command in self.commands.items():
            print(f"{key}: {command.label}")
        print(f"{EXIT_KEY}: Exit")

    def run(self) -> None:
        while True:
            self._print_menu()
            action = input("Enter your choice: ").strip()
            if action == EXIT_KEY:
                print("Bye!")
                return

            if action not in self.commands.keys():
                print("Invalid choice. "
                      "Please choose from the available options...")
                continue

            try:
                self.commands[action].execute()
            except Exception as e:
                print(e)
