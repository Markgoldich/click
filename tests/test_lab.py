import click
from click.testing import CliRunner


@click.command()
def hello():
    click.echo("Hello, world!")


def test_hello():
    runner = CliRunner()
    result = runner.invoke(hello)

    assert result.exit_code == 0
    assert result.output == "Hello, world!\n"
