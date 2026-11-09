## Rules to Implement to cover all possible sentences for the acceptable inputs
# Rules for Noun Pharse
    # Noun Phrase → Determiner + Noun Singular
    # Noun Phrase → Determiner + Noun Plural
    # Noun Phrase → Determiner + Positive Adjective + Noun Singular

# Rules for Verb Pharse
    # Verb Phrase → Verb Present Tense + Noun Phrase
    # Verb Phrase → Verb Past Tense + Noun Phrase
    # Verb Phrase → Preposition + Noun Phrase

## S[NP[DET[Word]NN[Word]][VP[VPT[Word]NP[DET[Word]JJ[Word]NN[Word]]]]

# currentlist () [('the', 'dt'), ('man', 'nn'), ('dislikes', 'vbz'), ('the', 'dt'), ('new', 'jj'), ('dog', 'nn')]

## for each in PoSList


