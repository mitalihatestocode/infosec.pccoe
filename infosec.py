import numpy as np

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def generate_playfair_matrix(key):
    key = "".join(dict.fromkeys(key.upper().replace("J", "I")))
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = ""
    for ch in key + alphabet:
        if ch not in matrix:
            matrix += ch
    return [list(matrix[i:i+5]) for i in range(0, 25, 5)]

def playfair_prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            prepared += a + 'X'
            i += 1
        else:
            prepared += a + b
            i += 2
    if len(prepared) % 2 != 0:
        prepared += 'X'
    return prepared

def playfair_encrypt(text, key):
    matrix = generate_playfair_matrix(key)
    prepared = playfair_prepare_text(text)
    encrypted = ""
    for i in range(0, len(prepared), 2):
        a, b = prepared[i], prepared[i+1]
        r1, c1 = [(r, row.index(a)) for r, row in enumerate(matrix) if a in row][0]
        r2, c2 = [(r, row.index(b)) for r, row in enumerate(matrix) if b in row][0]
        if r1 == r2:
            encrypted += matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
        elif c1 == c2:
            encrypted += matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
        else:
            encrypted += matrix[r1][c2] + matrix[r2][c1]
    return encrypted

def playfair_decrypt(text, key):
    matrix = generate_playfair_matrix(key)
    decrypted = ""
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        r1, c1 = [(r, row.index(a)) for r, row in enumerate(matrix) if a in row][0]
        r2, c2 = [(r, row.index(b)) for r, row in enumerate(matrix) if b in row][0]
        if r1 == r2:
            decrypted += matrix[r1][(c1-1)%5] + matrix[r2][(c2-1)%5]
        elif c1 == c2:
            decrypted += matrix[(r1-1)%5][c1] + matrix[(r2-1)%5][c2]
        else:
            decrypted += matrix[r1][c2] + matrix[r2][c1]
    return decrypted

def hill_encrypt(text, key_matrix):
    text = text.upper().replace(" ", "")
    while len(text) % len(key_matrix) != 0:
        text += 'X'
    encrypted = ""
    for i in range(0, len(text), len(key_matrix)):
        block = np.array([ord(c) - ord('A') for c in text[i:i+len(key_matrix)]])
        encrypted_block = np.dot(key_matrix, block) % 26
        encrypted += "".join(chr(num + ord('A')) for num in encrypted_block)
    return encrypted

def hill_decrypt(text, key_matrix):
    det = int(round(np.linalg.det(key_matrix))) % 26
    det_inv = pow(det, -1, 26)
    key_matrix_inv = (det_inv * np.round(det * np.linalg.inv(key_matrix)).astype(int)) % 26
    decrypted = ""
    for i in range(0, len(text), len(key_matrix)):
        block = np.array([ord(c) - ord('A') for c in text[i:i+len(key_matrix)]])
        decrypted_block = np.dot(key_matrix_inv, block) % 26
        decrypted += "".join(chr(num + ord('A')) for num in decrypted_block)
    return decrypted

def vigenere_encrypt(text, key):
    result = ""
    key = key.upper()
    i = 0
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[i % len(key)]) - ord('A')
            result += chr((ord(char) - base + shift) % 26 + base)
            i += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.upper()
    i = 0
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[i % len(key)]) - ord('A')
            result += chr((ord(char) - base - shift) % 26 + base)
            i += 1
        else:
            result += char
    return result

def menu():
    while True:
        print("\n--- Substitution Cipher Menu ---")
        print("1. Caesar Cipher")
        print("2. Playfair Cipher")
        print("3. Hill Cipher")
        print("4. Vigenere Cipher")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            msg = input("Enter message: ")
            shift = int(input("Enter shift: "))
            enc = caesar_encrypt(msg, shift)
            dec = caesar_decrypt(enc, shift)
            print(f"Encrypted: {enc}\nDecrypted: {dec}")

        elif choice == '2':
            msg = input("Enter message: ")
            key = input("Enter key: ")
            enc = playfair_encrypt(msg, key)
            dec = playfair_decrypt(enc, key)
            print(f"Encrypted: {enc}\nDecrypted: {dec}")

        elif choice == '3':
            msg = input("Enter message (A-Z only): ").upper().replace(" ", "")
            size = int(input("Enter matrix size (e.g., 2 for 2x2): "))
            print("Enter key matrix row by row:")
            key_matrix = []
            for _ in range(size):
                row = list(map(int, input().split()))
                key_matrix.append(row)
            key_matrix = np.array(key_matrix)
            enc = hill_encrypt(msg, key_matrix)
            dec = hill_decrypt(enc, key_matrix)
            print(f"Encrypted: {enc}\nDecrypted: {dec}")

        elif choice == '4':
            msg = input("Enter message: ")
            key = input("Enter key: ")
            enc = vigenere_encrypt(msg, key)
            dec = vigenere_decrypt(enc, key)
            print(f"Encrypted: {enc}\nDecrypted: {dec}")

        elif choice == '5':
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
