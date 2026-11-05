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

def matchPoS(PoS, token, Array):


    match(PoS):
        case 'dt':
            #print("Determiner Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        
        case 'nns':
            #print("Noun plural Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        
        case 'in':
           # print("Preposition Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)

        case 'jj':
           # print("Adjective Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        case 'nn':
            #print("Noun singular Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        case 'vbp':
            #print("Verb Past Tense Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        case 'vbz':
           # print("Verb Past Tense Found at index " + str(i))
            Array.append(PoS)
            Array.append(token)
        case _:
            print("Not Found")


def lookup(sentence):
    Lexicon = generateLexicon()
    final_array = []

    for token in tokenize(sentence):
        found = False
        for i in range(len(Lexicon)):
            if token == Lexicon[i]['Word']:
                found = True
                if (found):
                   PoS =  Lexicon[i]['PoS']
                   matchPoS(PoS, token, final_array)
        if not found:
            print(token + " not found in Lexicon")  

    return final_array
    

Sentence1 = "The man dislikes the new dog"
Sentence2 = "The man likes the new dog"

Sentence3 = "The men dislike the new dog"
Sentence4 = "The men like the new dogs"

Tokenized_Array = lookup(Sentence1)

print(Tokenized_Array)


    
            
         
            