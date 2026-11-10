import json

## Generates Lexion for Lexicon.json into a dictionary of LexiconEntries
def generateLexicon():
    with open('Lexicon.json', 'r', encoding="utf-8") as file:
        data = json.load(file)
        return data['LexiconEntries']
## Takes a sentence and tokenizes it into a list of words, all in lower case 
def tokenize(sentence):
    if(type(sentence) != str):
        print("Must be type of String")
    else:
        return str.split(sentence.lower())
## Looks up each token in the sentence to match it to a Lexicon Entry and returns a list of tuples with the token and PoS tag.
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

PoSList = lookup(Sentence1) #List to contain all words in the sentence and their Parts of Speach tags.
npList = [] # List to contain all Noun Phrases in the sentence and leave the remaining words to be processed for Verb Phrases
finalList = [] # Lists all Verb and Noun Phrases in the sentence. 
item = 0
# Rules for Noun Pharse    
while item < len(PoSList) - 1:
    #Noun Phrase → Determiner + Noun Singular
    if str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'nn': 
        npList.append(('NP', f'{PoSList[item][0]}, {PoSList[item][1]}', f'{PoSList[item + 1][0]}, {PoSList[item + 1][1]}'))
        PoSList.pop(item) 
        PoSList.pop(item)
        #item = 0 ## Unneeded as while loop will not increment like for loop, and will be true until lenght of POSList is 0  

    # Noun Phrase → Determiner + Noun Plural            
    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'nns': 
        npList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]}", f"{PoSList[item + 1][0]} {PoSList[item + 1][1]}"))
        PoSList.pop(item) 
        PoSList.pop(item)
        #item = 0 ## Unneeded as while loop will not increment like for loop, and will be true until lenght of POSList is 0  

    # Noun Phrase → Determiner + Positive Adjective + Noun Singular
    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'jj' and str(PoSList[item + 2][1]) == 'nn': 
        npList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]}", f"{PoSList[item + 1][0]} {PoSList[item + 1][1]}", f"{PoSList[item + 2][0]} {PoSList[item + 2][1]}"))
        PoSList.pop(item) 
        PoSList.pop(item)
        PoSList.pop(item)
        #item = 0 ## Unneeded as while loop will not increment like for loop, and will be true until lenght of POSList is 0  

    # Noun Phrase → Determiner + Positive Adjective + Noun Plural
    elif str(PoSList[item][1]) == 'dt' and str(PoSList[item + 1][1]) == 'jj' and str(PoSList[item + 2][1]) == 'nns':
            npList.append(('NP', f"{PoSList[item][0]} {PoSList[item][1]}", f"{PoSList[item + 1][0]} {PoSList[item + 1][1]}", f"{PoSList[item + 2][0]} {PoSList[item + 2][1]}"))
            PoSList.pop(item) 
            PoSList.pop(item)
            PoSList.pop(item)
            #item = 0 ## Unneeded as while loop will not increment like for loop, and will be true until lenght of POSList is 0  
    else:
        npList.append((PoSList[item]))
        PoSList.pop(item)
        #item = 0 ## Unneeded as while loop will not increment like for loop, and will be true until lenght of POSList is 0  

# Rules for Verb Pharse    
while item < len(npList) - 1:
    # Verb Phrase → Preposition + Noun Phrase
    if str(npList[item][1]) == 'in' and str(npList[item + 1][0]) == 'NP':
        finalList.append(('VP', f'{npList[item][1]} {npList[item][0]}', npList[item + 1]))
        npList.pop(item) 
        npList.pop(item)
    # Verb Phrase → Verb Past Tense + Noun Phrase
    elif str(npList[item][1]) == 'vbp' and str(npList[item + 1][0]) == 'NP':
        finalList.append(('VP', f'{npList[item][1]} {npList[item][0]}', npList[item + 1]))
        npList.pop(item) 
        npList.pop(item)
    # Verb Phrase → Verb Present Tense + Noun Phrase
    elif str(npList[item][1]) == 'vbz' and str(npList[item + 1][0]) == 'NP':
        finalList.append(('VP', f'{npList[item][1]} {npList[item][0]}', npList[item + 1]))
        npList.pop(item) 
        npList.pop(item)
    else:
        finalList.append((npList[item]))
        npList.pop(item)


print("Final List: ", finalList)