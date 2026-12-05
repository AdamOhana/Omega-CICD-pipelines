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


def feed(monkeypatch, answers):
    """Fake the user's typing. Always end with EXIT_KEY or the loop never stops."""
    it = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _: next(it))
