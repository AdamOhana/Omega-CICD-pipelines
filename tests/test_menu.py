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
    """Fake the user's typing.
    Always end with EXIT_KEY or the loop never stops."""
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


def test_valid_choice_runs_command_once(monkeypatch):
    cmd = FakeCommand()
    feed(monkeypatch, ["1", EXIT_KEY])
    Menu({"1": cmd}).run()
    assert cmd.calls == 1


def test_only_chosen_command_runs(monkeypatch):
    first, second = FakeCommand(), FakeCommand()
    feed(monkeypatch, ["2", EXIT_KEY])
    Menu({"1": first, "2": second}).run()
    assert (first.calls, second.calls) == (0, 1)


def test_repeated_choices(monkeypatch):
    cmd = FakeCommand()
    feed(monkeypatch, ["1", "1", "1", EXIT_KEY])
    Menu({"1": cmd}).run()
    assert cmd.calls == 3


def test_invalid_choice_runs_nothing(monkeypatch, capsys):
    cmd = FakeCommand()
    feed(monkeypatch, ["banana", "99", EXIT_KEY])
    Menu({"1": cmd}).run()
    assert cmd.calls == 0
    assert "Invalid" in capsys.readouterr().out   # assumes this wording


def test_whitespace_is_stripped(monkeypatch):
    cmd = FakeCommand()
    feed(monkeypatch, ["  1  ", EXIT_KEY])
    Menu({"1": cmd}).run()
    assert cmd.calls == 1


def test_command_error_is_reported_and_loop_continues(monkeypatch, capsys):
    bad = FakeCommand(error=ValueError("boom"))
    good = FakeCommand()
    feed(monkeypatch, ["1", "2", EXIT_KEY])
    Menu({"1": bad, "2": good}).run()
    assert "boom" in capsys.readouterr().out
    assert good.calls == 1    # the menu survived the error
