from cli.menu import EXIT_KEY, Menu


class FakeCommand:
    """Stands in for a real command and records how it was used."""

    def __init__(self, label="Fake", error=None):
        self.label = label
        self.error = error
        self.calls = 0

    def execute(self):
        self.calls += 1
        if self.error:
            raise self.error
