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

    for token in tokenize(sentence):
        found = False
        for i in range(len(Lexicon)):
            if token == Lexicon[i]['Word']:
                print(token + " was found at index " + str(i))
                found = True
                break
             
        if not found:
            print(token + " not found in Lexicon")   
    

Sentence1 = "The man dislikes the new dog"
Sentence2 = "The man likes the new dog"

Sentence3 = "The men dislike the new dog"
Sentence4 = "The men like the new dogs"

lookup(Sentence1)
    
            
         
            