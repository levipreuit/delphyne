"""Tests for the delphyne CLI."""

from typer.testing import CliRunner

from delphyne.cli import app

runner = CliRunner()


def test_hello_greets_by_name() -> None:
    result = runner.invoke(app, ["hello", "Ada"])
    assert result.exit_code == 0
    assert "Hello, Ada!" in result.output


def test_hello_defaults_to_world() -> None:
    result = runner.invoke(app, ["hello"])
    assert result.exit_code == 0
    assert "Hello, world!" in result.output


def test_version_prints_installed_version() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert result.output.strip()
