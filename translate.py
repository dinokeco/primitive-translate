import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import sys

def load_vectors(filename):
    vectors = {}
    try:
        with open(filename, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                word = parts[0]
                vector = [float(x) for x in parts[1:]]
                vectors[word] = np.array(vector)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        sys.exit(1)
    return vectors

def translate():
    print("Loading embeddings...")
    en_vectors = load_vectors("en.txt")
    es_vectors = load_vectors("es.txt")
    
    # Pre-build Spanish matrix for faster similarity check
    es_words = list(es_vectors.keys())
    es_matrix = np.array([es_vectors[w] for w in es_words])
    
    print("Welcome to the Primitive Translate System!")
    print("Enter 'exit' to quit.")
    
    while True:
        word = input("\nEnter English word for translation: ").strip().lower()
        
        if word == 'exit':
            break
        
        if word not in en_vectors:
            print(f"Word '{word}' not found in English embeddings.")
            continue
            
        # Get vector for English word
        v1 = en_vectors[word].reshape(1, -1)
        
        # Compute similarities with all Spanish words
        similarities = cosine_similarity(v1, es_matrix)[0]
        
        # Find the best match
        best_idx = np.argmax(similarities)
        best_word = es_words[best_idx]
        best_score = similarities[best_idx]
        
        print(f"Translation (Spanish): {best_word} (Similarity: {best_score:.4f})")

if __name__ == "__main__":
    translate()
