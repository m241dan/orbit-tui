"""The ``orbit-tui`` command: orbit's terminal frontend."""

import typer

from orbit_tui.chat import chat

app = typer.Typer(help="Orbit's terminal frontend.", no_args_is_help=True)


@app.callback()
def describe() -> None:
    """Orbit's terminal frontend."""


app.command()(chat)
