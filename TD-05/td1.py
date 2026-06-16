import string
import random
import math
import matplotlib.pyplot as plt



ensembles = {
    "ascii_lowercase":            string.ascii_lowercase,
    "ascii_letters":              string.ascii_letters,
    "digits":                     string.digits,
    "letters+digits+punctuation": string.ascii_letters + string.digits + string.punctuation,
}

def generate_key(charset, length):
    return ''.join(random.choice(charset) for _ in range(length))

def calculate_entropy(key, charset):
    L = len(set(charset))  # taille de l'alphabet
    N = len(key)
    return N * math.log2(L) if L > 0 else 0

longueurs = [8, 16, 32]

for longueur in longueurs:
    print(f"\n--- Longueur de clé : {longueur} caractères ---")
    for nom, charset in ensembles.items():
        cle = generate_key(charset, longueur)
        entropie = calculate_entropy(cle, charset)
        print(f"  {nom:35} | Clé: {cle[:20]}... | Entropie: {entropie:.2f} bits")

print("\n=> Conclusion: Plus l'alphabet est grand et la clé longue, plus l'entropie est élevée.")
print("   Les clés avec lettres+chiffres+ponctuation sont les plus sécurisées.")

