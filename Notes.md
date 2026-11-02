# Notes

## Sentences
### The man dislikes the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'man', 'dislikes', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('man', 'NN'), ('dislikes', 'VBZ'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NN[man]][VP[VBZ[dislikes]][NP[DET[the]][JJ[new]][NN[dog]]]]]

SENTENCE
    NP 
        DT - The
        NN - man
    VP
        VBZ - dislikes
        NP
            DT - the
            JJ - new
            NN - dog


### The man likes the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'man', 'likes', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('man', 'NN'), ('likes', 'VBZ'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NN[man]][VP[VBZ[likes]][NP[DET[the]][JJ[new]][NN[dog]]]]]

SENTENCE
    NP 
        DT - The
        NN - man
    VP
        VBZ - likes
        NP
            DT - the
            JJ - new
            NN - dog

### The men dislike the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'men', 'dislike', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('men', 'NNS'), ('dislike', 'VBP'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DET[The]NNS[men]][VP[VBP[dislike]][NP[DET[the]][JJ[new]][NN[dog]]]]]

SENTENCE
    NP 
        DT - The
        NNS - men
    VP
        VBZ - dislike
        NP
            DT - the
            JJ - new
            NN - dog

### The men like the new dog
NLTK Breakdown - Baseline

Tokens : ['The', 'men', 'like', 'the', 'new', 'dog']
PoS : [('The', 'DT'), ('men', 'NNS'), ('like', 'IN'), ('the', 'DT'), ('new', 'JJ'), ('dog', 'NN')]

S[NP[DT[The]NNS[men]][VP[IN[like]][NP[DT[the]][JJ[new]][NN[dog]]]]]

SENTENCE
    NP 
        DT - The
        NNS - men
    VP
        IN - like
        NP
            DT - the
            JJ - new
            NN - dog

## Treebank
DT - Determiner

NNS - Noun plural

IN - Preposition

JJ - positive adjective

NN - Noun Singular

VBP - Verb Past Tense (First Person)

VBZ - Verb Present Tense (Third Person)