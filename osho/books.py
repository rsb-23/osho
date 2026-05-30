import click

LIBRARY = {
    "OSHO Singles": {
        "books": 26,
        "description": "Short, powerful talks on specific themes like love, fear, and freedom.",
    },
    "Osho Insights for a New Way of Living": {
        "books": 13,
        "description": "Focuses on mindfulness, meditation, and spiritual living.",
    },
    "Talks on Nietzsche’s Thus Spoke Zarathustra": {
        "books": 2,
        "description": "Deep dives into existential philosophy.",
    },
    "The Art": {"books": 6, "description": "On creativity, awareness, and living artistically."},
    "The Rajneesh Bible": {"books": 12, "description": "A modern reinterpretation of religious texts."},
    "Woman - Man - Children": {
        "books": 3,
        "description": "Explores relationships, gender dynamics, and emotional intelligence.",
    },
    "Yoga: The Alpha and the Omega": {"books": 10, "description": "Comprehensive guide to yoga and meditation."},
}


def show_books():
    for series, details in LIBRARY.items():
        click.secho(f"{series} ({details['books']} books):", bold=True, fg="blue")
        click.echo(f"      {details['description']}")
