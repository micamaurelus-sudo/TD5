import string
import random
import math
import matplotlib.pyplot as plt


def caesar_encrypt(message, shift=3):
    encrypted = ""
    for c in message:
        if c.isupper():
            encrypted += chr((ord(c) - 65 + shift) % 26 + 65)
        elif c.islower():
            encrypted += chr((ord(c) - 97 + shift) % 26 + 97)
        elif c.isdigit():
            encrypted += chr((ord(c) - 48 + shift) % 10 + 48)
        else:
            encrypted += c
    return encrypted

def caesar_decrypt(cipher, shift=3):
    return caesar_encrypt(cipher, -shift)

# Tests
tests = [
    ("hello world", 3),       # minuscules
    ("HELLO WORLD", 3),       # majuscules
    ("Bonjour 123!", 4),      # mixte avec chiffres
    ("Python est cool", 7),   # autre décalage
]

for message, shift in tests:
    chiffre = caesar_encrypt(message, shift)
    dechiffre = caesar_decrypt(chiffre, shift)
    print(f"  Original  : {message}")
    print(f"  Chiffré   : {chiffre}  (décalage={shift})")
    print(f"  Déchiffré : {dechiffre}")
    print(f"  Vérif OK  : {message == dechiffre}")
    print()

