"""Render the flashcard deck from deck.json into the site template."""
import json
from pathlib import Path
from string import Template

DECK = json.load(open("deck.json"))
SITE = Path("site")
PAGE = Template(Path("templates/deck.html").read_text())


def card(item):
    level = item["difficulty"]
    return ('<div class="card" data-level="' + level + '" data-id="' + item["id"] + '"><div class="inner">'
            '<div class="face front"><span class="tag">' + level + '</span><div>' + item["front"] + '</div></div>'
            '<div class="face back"><span class="tag">answer</span><div>' + item["back"] + '</div></div>'
            '</div></div>')


def main():
    cards = "".join(card(item) for item in DECK["cards"])
    title = DECK["deck"]
    body = ("<h1>" + title + "</h1>"
            '<p class="lead">' + str(len(DECK["cards"])) + ' cards. Click a card to see the answer.</p>'
            '<div class="filters"><button data-level="all" class="on">All</button>'
            '<button data-level="easy">Easy</button><button data-level="medium">Medium</button>'
            '<button data-level="hard">Hard</button></div>'
            '<div class="grid">' + cards + '</div>')
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body, deck=title))
    page = (SITE / "index.html").read_text()
    missing = [item["id"] for item in DECK["cards"] if item["id"] not in page]
    if missing:
        raise SystemExit("Deck page is missing cards: " + ", ".join(missing))
    print("Built the deck: " + str(len(DECK["cards"])) + " cards")


if __name__ == "__main__":
    main()
