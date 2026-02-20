import click

from osho.__about__ import BANNER, __version__
from osho.books import get_books


@click.group(help=BANNER)
@click.version_option(__version__, "-V", "--version")
@click.help_option("-h", "--help")
def cli():
    pass


@cli.command()
def books():
    all_books = get_books()
    click.echo(all_books)


if __name__ == "__main__":
    cli()
