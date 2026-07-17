"""Command-line interface for delphyne."""

from importlib import metadata
from typing import Annotated

import typer

app = typer.Typer(no_args_is_help=True)


@app.command()
def hello(
    name: Annotated[str, typer.Argument(help="Name to greet.")] = "world",
) -> None:
    """Greet NAME."""
    typer.echo(f"Hello, {name}!")


@app.command()
def version() -> None:
    """Print the installed delphyne version."""
    typer.echo(metadata.version("delphyne"))
