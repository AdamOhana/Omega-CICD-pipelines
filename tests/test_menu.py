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


def test_exit_immediately(monkeypatch):
    cmd = FakeCommand()
    feed(monkeypatch, [EXIT_KEY])
    Menu({"1": cmd}).run()
    assert cmd.calls == 0


def test_menu_lists_labels(monkeypatch, capsys):
    commands = {"1": FakeCommand("First"), "2": FakeCommand("Second")}
    feed(monkeypatch, [EXIT_KEY])
    Menu(commands).run()
    out = capsys.readouterr().out
    assert "1: First" in out      # assumes the "key: label" format
    assert "2: Second" in out

