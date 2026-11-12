# Notes

## Sentences
### The man dislikes the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'man', 'dislikes', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('man', 'NN'), ('dislikes', 'VBZ'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NN[man]][VP[VBZ[dislikes]][NP[DET[the]][JJ[new]][NN[dog]]]]]
S[NP[DT[the]NN[man]][VP[VBZ[dislikes]][NP[DT[the][JJ[new][NN[dog]]]]]

#### SENTENCE
    NP 
        DT - The
        NN - man
    VP
        VBZ - dislikes
        NP
            DT - the
            JJ - new
            NN - dog

#### SENTENCE RULES
- Sentence -> Noun Pharse + Verb Phrase [Ignore in Switch Case]
- Noun Phase -> Determiner + Noun Singular
- Verb Phase - > Verb Present Tense + Noun Phase
- Noun Phase - > Determiner + positive adjective + Noun Singular

##### Implementation idea
// For each token 
// Go though the switch case of rules if not match add 1 token repeat until match found

### The man likes the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'man', 'likes', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('man', 'NN'), ('likes', 'VBZ'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NN[man]][VP[VBZ[likes]][NP[DET[the]][JJ[new]][NN[dog]]]]]

#### SENTENCE
    NP 
        DT - The
        NN - man
    VP
        VBZ - likes
        NP
            DT - the
            JJ - new
            NN - dog

#### SENTENCE RULES
- Sentence → Noun Phrase + Verb Phrase (ignore in switch case)
- Noun Phrase → Determiner + Noun Singular
- Verb Phrase → Verb Present Tense + Noun Phrase
- Noun Phrase → Determiner + Positive Adjective + Noun Singular

### The men dislike the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'men', 'dislike', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('men', 'NNS'), ('dislike', 'VBP'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NNS[men]][VP[VBP[dislike]][NP[DET[the]][JJ[new]][NN[dog]]]]]

#### SENTENCE
    NP 
        DT - The
        NNS - men
    VP
        VBP - dislike
        NP
            DT - the
            JJ - new
            NN - dog

##### SENTENCE RULES
- Sentence → Noun Phrase + Verb Phrase (ignore in switch case)
- Noun Phrase → Determiner + Noun Plural
- Verb Phrase → Verb Past Tense + Noun Phrase
- Noun Phrase → Determiner + Positive Adjective + Noun Singular

### The men like the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'men', 'like', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('men', 'NNS'), ('like', 'IN'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DT[The]NNS[men]][VP[IN[like]][NP[DT[the]][JJ[new]][NN[dog]]]]]

#### SENTENCE
    NP 
        DT - The
        NNS - men
    VP
        IN - like
        NP
            DT - the
            JJ - new
            NN - dog
            
##### SENTENCE RULES
Sentence → Noun Phrase + Verb Phrase (ignore in switch case)
Noun Phrase → Determiner + Noun Plural
Verb Phrase → Preposition + Noun Phrase
Noun Phrase → Determiner + Positive Adjective + Noun Singular

## Treebank
DT - Determiner

NNS - Noun plural

IN - Preposition

JJ - positive adjective

NN - Noun Singular

VBP - Verb Past Tense (First Person)

VBZ - Verb Present Tense (Third Person)


## Pseudocode

// Selection of the 4 strings (1 - 4) or take input from user
// Break string down into tokens using java StringTokenizer

// Store Tokens in an Array? -- Size is len of string * 2 

### For PoS Information
// While hasMoreTokens
    // counter = 0
    // Search for Token in Lexicon
    // If Found get PoS from its Entry
    // Store PoS in array at counter + 1 and shift all elements 
    // counter++

### For Pharse
// For each index (i)
    // Check i & i+1 ?
    // If match a set of rules 
    // Assign words to group


### Stringbuilder
// String ... = S (All strings will begin with Sentence)
// For each index in array add [ + index 1 (Pos) {Word} + ] + [ + index 2 (PoS) {Word} + ] ....

// For each [ inserted there needs to be an equal number of ] -- Throw Error
// If one entry does not have a PoS or Word -- Throw Error 



