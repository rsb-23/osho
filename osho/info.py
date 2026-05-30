from datetime import date

import click


class Osho:
    # Identity
    NAME = "Osho"
    BIRTH_NAME = "Chandra Mohan Jain"
    ALIASES = "Acharya Rajneesh", "Bhagwan Shree Rajneesh", "Osho"

    # Life
    BIRTH_DATE = date(1931, 12, 11)
    DEATH_DATE = date(1990, 1, 19)
    AGE = (DEATH_DATE - BIRTH_DATE).days // 365

    # Background
    NATIONALITY = "Indian"
    BIRTHPLACE = "Kuchwada, Madhya Pradesh, India"
    OCCUPATIONS = "Spiritual Teacher", "Mystic", "Philosopher", "Author"

    # Movement
    MOVEMENT = "Rajneesh Movement"
    RELIGION = "Non-denominational spirituality"

    # Locations
    ASHRAMS = {"Pune": "Pune, Maharashtra, India", "Oregon": "Rajneeshpuram, Oregon, USA"}

    # Publications
    NOTABLE_BOOKS = (
        "The Book of Secrets",
        "Courage: The Joy of Living Dangerously",
        "The Mustard Seed",
        "The Art of Dying",
        "Awareness",
        "Freedom",
    )

    # Website
    WEBSITE = "https://www.osho.com"

    # Summary
    DESCRIPTION = (
        "Indian spiritual teacher known for teachings on meditation, awareness, personal freedom, love, "
        "and consciousness."
    )


def show_intro():
    """returns short introduction of Osho"""
    data = {
        "Name": Osho.NAME,
        "Lived": f"11 Dec 1931 - 19 Jan 1990 ({Osho.AGE})",
        "Birth Name": Osho.BIRTH_NAME,
        "Birth Place": Osho.BIRTHPLACE,
        "Aliases": Osho.ALIASES,
        "Wikipedia": "https://en.wikipedia.org/wiki/Rajneesh",
    }

    width = max(len(k) for k in data)

    for key, value in data.items():
        click.echo(click.style(key.ljust(width), bold=True) + f" | {value}")
