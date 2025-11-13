import random
import sys

MORSE_DICTIONARY = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', ' ': '/'
}

def encrypt(plaintext, dot, dash, space):
    plaintext = plaintext.upper()
    morse_code = ' '.join(MORSE_DICTIONARY[char] for char in plaintext if char in MORSE_DICTIONARY)
    ciphertext = ""
    for char in morse_code:
        if char == '.':
            ciphertext += random.choice(dot)
        elif char == '-':
            ciphertext += random.choice(dash)
        elif char == ' ' or char == '/':
            ciphertext += random.choice(space)

    return ciphertext

def decrypt(ciphertext, dot, dash, space):
    morse_decrypted = ""
    for char in ciphertext:
        if ciphertext.index(char) > 1 and ciphertext[ciphertext.index(char) - 1] in space and ciphertext[ciphertext.index(char)] in space:
            morse_decrypted.removesuffix(' ')
            morse_decrypted += '/'
        if char in dot:
            morse_decrypted += '.'
        elif char in dash:
            morse_decrypted += '-'
        elif char in space:
            morse_decrypted += ' '

    words = morse_decrypted.split('  ')
    plaintext = ""
    for w in words:
        letters = w.split()
        for l in letters:
            for key, value in MORSE_DICTIONARY.items():
                if value == l:
                    plaintext += key
                    break
        plaintext += ' '

    return plaintext

print("\n\n-------- PLAINTEXT --------")
print("Enter the plaintext you want to encrypt via Pollux Cipher here.\n")
plaintext = input("Plaintext: ")
for char in plaintext:
    if not(char.upper() in MORSE_DICTIONARY):
        print(f"\nError: The character {char} cannot be translated into Morse Code.")
        sys.exit()
         
print("-------- CORRESPONDENCE TABLE --------")
print("For the following inputs, separate each character you want to map to corresponding Morse symbols by a keyboard space.\n")

dot = input("DOT (.) Corresponding Characters: ").split()
dash = input("DASH (-) Corresponding Characters: ").split()
space = input("LETTER SEPARATOR Corresponding Characters: ").split()

for i in range(len(dot)):
    for j in range(len(dash)):
        if dot[i] == dash[j]:
            print("\nError: Correspondence of plaintext symbol to Morse Code symbol is not one-to-one.")
            sys.exit()
        for k in range(len(space)):
            if dot[i] == space[k] or dash[j] == space[k]:
                print("\nError: Correspondence of plaintext symbol to Morse Code symbol is not one-to-one.")
                sys.exit()

print("\n\n-------- SUMMARY --------")
ciphertext = encrypt(plaintext, dot, dash, space)
plaintext = decrypt(ciphertext, dot, dash, space)


print(f"Plaintext: {plaintext}")
print(f"Ciphertext: {ciphertext}")