"""The command-line app the tests run: orbit's own commands with the TUI's ``chat`` beside them,
as a machine with both installed has them."""

import typer
from orbit.cli import app as orbit_app

from orbit_tui.chat import chat

app = typer.Typer(help="Orbit's commands, with the terminal frontend's.", no_args_is_help=True)
app.add_typer(orbit_app)
app.command()(chat)
