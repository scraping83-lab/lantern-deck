"""Every card needs a front, a back and a known difficulty, and ids are unique."""
import json
import sys
DECK = json.load(open("deck.json"))
DIFFICULTIES= ("easy", "medium", "hard")
REQUIRED = ("id", "front", "back", "difficulty")
def main():
  cards = DECK["cards"]
  failures = []
  seen = set()
  for card in cards:
    cid = card.get("id", "card without id")
    for key in REQUIRED:
      if not card.get(key):
        failures.append(f'{cid}: missing "{key}"')
      if card.get("difficulty") and card["difficulty"] not in DIFFICULTIES:
        failures.append(f'{cid}: difficulty "{card["difficulty"]}" is not one of easy, medium, hard')
    if cid in seen:
      failures.append(f"{cid}: duplicate id")
    seen.add(cid)
  if failures:
    print("Deck failures:")
    for failure in failures:
      print(f"- {failure}")
    sys.exit(1)
  print(f"All {len(cards)} cards pass the deck checks")
if __name__ == "__main__":
  main()
    
        
        
        
