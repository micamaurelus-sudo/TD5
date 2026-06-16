import string
import random
import math
import matplotlib.pyplot as plt


def calculate_entropy(text, alphabet):
    # Calculate entropy of text based on alphabet
    char_counts = {}
    for char in text:
        if char in alphabet:
            char_counts[char] = char_counts.get(char, 0) + 1
    
    if len(char_counts) == 0:
        return 0
    
    entropy = 0
    text_len = len(text)
    for count in char_counts.values():
        probability = count / text_len
        entropy -= probability * math.log2(probability)
    
    return entropy


def xor_cipher(message, key):
    # Répéter la clé si elle est plus courte que le message
    key_repeated = (key * (len(message) // len(key) + 1))[:len(message)]
    result = ''.join(chr(ord(m) ^ ord(k)) for m, k in zip(message, key_repeated))
    return result

message_xor = "Cryptographie XOR"

# Générer une clé aléatoire de même longueur avec string.printable
cle_xor = ''.join(random.choice(string.printable[:-5]) for _ in range(len(message_xor)))

chiffre_xor = xor_cipher(message_xor, cle_xor)
dechiffre_xor = xor_cipher(chiffre_xor, cle_xor)

print(f"  Message original  : {message_xor}")
print(f"  Clé XOR           : {cle_xor}")
print(f"  Message chiffré   : {repr(chiffre_xor)}")
print(f"  Message déchiffré : {dechiffre_xor}")
print(f"  Vérif OK          : {message_xor == dechiffre_xor}")

# Entropie de la clé XOR
entropie_xor = calculate_entropy(cle_xor, string.printable[:-5])
print(f"\n  Entropie de la clé XOR ({len(cle_xor)} caractères, alphabet printable) : {entropie_xor:.2f} bits")
print("  => XOR avec clé aléatoire = chiffrement très fort (proche du one-time pad)")

