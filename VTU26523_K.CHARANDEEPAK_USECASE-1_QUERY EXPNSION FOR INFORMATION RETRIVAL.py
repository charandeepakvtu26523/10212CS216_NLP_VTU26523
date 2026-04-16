import nltk
from nltk.corpus import wordnet

# Download resources (run once)
nltk.download('wordnet')
nltk.download('omw-1.4')

def expand_query(query):
    expanded_terms = set()
    
    words = query.split()
    
    for word in words:
        expanded_terms.add(word)  # original term
        
        # Get synonyms from WordNet
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                expanded_terms.add(lemma.name().replace("_", " "))
    
    return list(expanded_terms)

# Example usage
query = input("Enter query: ")
expanded_query = expand_query(query)

print("Original Query:", query)
print("Expanded Query Terms:", expanded_query)