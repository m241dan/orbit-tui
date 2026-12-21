"""Tests of the ``orbit-tui`` command."""

from typer.testing import CliRunner

from orbit_tui.cli import app

runner = CliRunner()


def test_the_command_lists_chat() -> None:
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0, result.output
    assert "Orbit's terminal frontend." in result.output
    assert "chat" in result.output


def test_chat_takes_the_options_orbit_chat_took() -> None:
    result = runner.invoke(app, ["chat", "--help"], env={"COLUMNS": "200"})

    assert result.exit_code == 0, result.output
    for option in ("--connect", "--remote", "--local", "--new", "--workspace"):
        assert option in result.output
