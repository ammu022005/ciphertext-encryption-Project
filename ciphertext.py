def encrypt(text, shift):
    ciphertext = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - start + shift) % 26 + start)
            ciphertext += encrypted_char
        else:
            ciphertext += char

    return ciphertext

# Input
plaintext = input("Enter text: ")
shift = int(input("Enter shift value: "))

ciphertext = encrypt(plaintext, shift)

print("Ciphertext:", ciphertext)