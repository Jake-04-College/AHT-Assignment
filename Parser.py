import json

def generateLexicon():
    with open('Lexicon.json', 'r', encoding="utf-8") as file:
        data = json.load(file)
        return data['LexiconEntries']
  
def tokenize(sentence):
    if(type(sentence) != str):
        print("Must be type of String")
    else:
        return str.split(sentence.lower())

def lookup(sentence):
    Lexicon = generateLexicon()
    PoSList = []

    for token in tokenize(sentence):
        found = False
        for i in range(len(Lexicon)):
            if token == Lexicon[i]['Word']:
                found = True
                if (found):
                   PoS =  Lexicon[i]['PoS']
                   PoSList.append((token, PoS))
        if not found:
            print(token + " not found in Lexicon")  

    return PoSList
    

Sentence1 = "The man dislikes the new dog"
Sentence2 = "The man likes the new dog"

Sentence3 = "The men dislike the new dog"
Sentence4 = "The men like the new dogs"


# Rules for Noun Pharse    

    
    # Noun Phrase → Determiner + Positive Adjective + Noun Singular

# Rules for Verb Pharse
    # Verb Phrase → Verb Present Tense + Noun Phrase
    # Verb Phrase → Verb Past Tense + Noun Phrase
    # Verb Phrase → Preposition + Noun Phrase

PoSList = lookup(Sentence4)

rulesList = []
item = 0
while item < len(PoSList) - 1:

    if str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'nn': # Noun Phrase → Determiner + Noun Singular
        rulesList.append(('NP', f'{PoSList[item][0]}, {PoSList[item][1]} | {PoSList[item + 1][0]}, {PoSList[item + 1][1]}'))
        PoSList.pop(item) 
        PoSList.pop(item)
        item = 0  

    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'nns': # Noun Phrase → Determiner + Noun Plural
        rulesList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]} | {PoSList[item + 1][0]} {PoSList[item + 1][1]}"))
        PoSList.pop(item) 
        PoSList.pop(item)
        item = 0

    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'jj' and str(PoSList[item + 2][1]) == 'nn': # Noun Phrase → Determiner + Positive Adjective + Noun Singular
        rulesList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]} | {PoSList[item + 1][0]} {PoSList[item + 1][1]} | {PoSList[item + 2][0]} {PoSList[item + 2][1]}"))
        PoSList.pop(item) 
        PoSList.pop(item)
        PoSList.pop(item)
        item = 0

    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'jj' and str(PoSList[item + 2][1]) == 'nns': # Noun Phrase → Determiner + Positive Adjective + Noun Plural
            rulesList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]} | {PoSList[item + 1][0]} {PoSList[item + 1][1]} | {PoSList[item + 2][0]} {PoSList[item + 2][1]}"))
            PoSList.pop(item) 
            PoSList.pop(item)
            PoSList.pop(item)
            item = 0

    else:
        rulesList.append(f"{PoSList[item][0]} {PoSList[item][1]}")
        PoSList.pop(item)
        item = 0

print("POS List: ", PoSList)

print("Rules List: ", rulesList)


    
            
         
            