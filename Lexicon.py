import json

with open('Lexicon.json', 'r', encoding="utf-8") as file:
    data = json.load(file)

LexiconEntires = data['LexiconEntries']
print(LexiconEntires[0]['Word'])


