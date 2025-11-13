MORSE_DICTIONARY = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..', ' ': '/'
}

print("-------- CORRESPONDENCE TABLE --------")
print("For the following inputs, separate each character you want to map to corresponding Morse symbols by a keyboard space.\n")

dot = input("DOT (.) Corresponding Characters: ").split()
dash = input("DASH (-) Corresponding Characters: ").split()
letter_separator = input("LETTER SEPARATOR Corresponding Characters: ").split()
word_space = input("WORD SPACE ( ) Corresponding Characters: ").split()

print("\n\n-------- PLAINTEXT --------")
print("Enter the plaintext you want to encrypt via Pollux Cipher here.\n")

plaintext = input("Plaintext: ")