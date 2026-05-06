import random

def generate_embeddings(filename, words, seed_vectors):
    with open(filename, 'w') as f:
        # Write seed words
        for word, vector in seed_vectors.items():
            vector_str = ",".join(map(str, vector))
            f.write(f"{word},{vector_str}\n")
        
        # Write filler words to reach 3000 total
        remaining = 3000 - len(seed_vectors)
        for i in range(remaining):
            word = f"{filename.split('.')[0]}_word_{i}"
            # Random vectors for filler
            vector = [round(random.random(), 2) for _ in range(3)]
            vector_str = ",".join(map(str, vector))
            f.write(f"{word},{vector_str}\n")

# Seed data based on the example
en_seeds = {
    "dog":   [0.9, 0.1, 0.3],
    "cat":   [0.9, 0.1, 0.2],
    "red":   [0.0, 0.9, 0.1],
    "blue":  [0.0, 0.9, 0.1],
    "whale": [0.8, 0.2, 0.9]
}

es_seeds = {
    "perro": [0.9, 0.1, 0.3],
    "gato":  [0.9, 0.1, 0.2],
    "rojo":  [0.0, 0.9, 0.1],
    "azul":  [0.0, 0.9, 0.1],
    "ballena":[0.8, 0.2, 0.9]
}

if __name__ == "__main__":
    print("Generating en.txt...")
    generate_embeddings("en.txt", 3000, en_seeds)
    print("Generating es.txt...")
    generate_embeddings("es.txt", 3000, es_seeds)
    print("Done.")
