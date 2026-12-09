# lantern-deck

Lantern Prep publishes exam flashcards as a web deck. The cards live in `deck.json` and are rendered into `templates/deck.html` (the brand page with the flip cards and the difficulty filter) and published as a static site from this repository.

Last month a card with an empty answer went live, and another one was tagged with a difficulty the filter did not recognise, so it never appeared when students filtered. From now on no deck change merges unless every card has an id, a front, a back and one of the three difficulties, and no id is used twice. The deck is rebuilt from the data on every change.
