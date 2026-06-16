import string
import random
import math
import matplotlib.pyplot as plt
import os


def generate_key(charset, longueur):
    return "".join(random.choice(charset) for _ in range(longueur))


def calculate_entropy(key, charset):
    if len(charset) == 0:
        return 0.0
    return len(key) * math.log2(len(charset))

longueurs_td4 = [4, 8, 16, 32]

alphabets_td4 = {
    "ascii_lowercase (L=26)":              string.ascii_lowercase,
    "ascii_letters (L=52)":               string.ascii_letters,
    "digits (L=10)":                      string.digits,
    "letters+digits+punct (L=94)":        string.ascii_letters + string.digits + string.punctuation,
}

plt.figure(figsize=(10, 6))

for nom, charset in alphabets_td4.items():
    entropies = []
    for longueur in longueurs_td4:
        cle = generate_key(charset, longueur)
        e = calculate_entropy(cle, charset)
        entropies.append(e)
        print(f"  {nom:35} | N={longueur:2d} | Entropie = {e:.2f} bits")
    plt.plot(longueurs_td4, entropies, marker='o', label=nom)

plt.xlabel("Longueur de la clé (N)")
plt.ylabel("Entropie H (bits)")
plt.title("TD4 : Entropie vs Longueur de clé selon l'alphabet")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Create output directory if it doesn't exist
os.makedirs("outputs", exist_ok=True)
plt.savefig("outputs/entropie_graphique.png", dpi=150)
plt.show()
print("\n  Graphique sauvegardé : outputs/entropie_graphique.png")

print("\n=> Conclusion:")
print("   L'entropie augmente LINÉAIREMENT avec la longueur de la clé.")
print("   Un grand alphabet (lettres+chiffres+ponctuation) donne beaucoup plus d'entropie.")
print("   Pour 128 bits de sécurité : clé longue + alphabet grand.")

