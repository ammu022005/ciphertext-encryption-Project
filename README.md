# Caesar Cipher Encryption in Python

## Description

This project implements a simple Caesar Cipher encryption algorithm in Python. The Caesar Cipher is a substitution cipher where each letter in the plaintext is shifted by a fixed number of positions in the alphabet.

## Features

* Encrypts uppercase and lowercase letters.
* Preserves spaces, numbers, and special characters.
* User-defined shift value.

## Python Code

```python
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

plaintext = input("Enter text: ")
shift = int(input("Enter shift value: "))

ciphertext = encrypt(plaintext, shift)

print("Ciphertext:", ciphertext)
```

## How to Run

1. Save the code in a file named `caesar_cipher.py`.
2. Open a terminal or command prompt.
3. Run the program:

```bash
python caesar_cipher.py
```

4. Enter the text and shift value when prompted.

## Example

### Input

```
Enter text: HELLO
Enter shift value: 3
```

### Output

```
Ciphertext: KHOOR
```

## Algorithm

1. Read the plaintext and shift value.
2. For each character:

   * If it is a letter, shift it by the specified value.
   * Otherwise, keep it unchanged.
3. Display the encrypted ciphertext.

## Author

Bhadra Menon

