import click

from osho.__about__ import BANNER, __version__
from osho.books import show_books
from osho.info import show_intro


@click.group(help=BANNER)
@click.version_option(__version__, "-V", "--version")
@click.help_option("-h", "--help")
def cli():
    pass


@cli.command()
def bio():
    """shows his intro"""
    show_intro()


@cli.command()
def books():
    """Books written by Osho"""
    show_books()


if __name__ == "__main__":
    cli()
