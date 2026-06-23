import re

# =========================================================
# MATRIX & KEY HANDLING
# =========================================================

def preprocess_key1(k1):
    """Remove duplicates and uppercase"""
    result = []
    for char in k1.upper():
        if char not in result:
            result.append(char)
    return result

def build_matrix(key1):
    key = preprocess_key1(key1)

    letters = [chr(i) for i in range(65, 91)]
    digits  = [str(i) for i in range(10)]
    symbols = ['@','#','$','%','&','*','?','!','.', '_', '+', '=', '-']

    pool = []
    for group in (key, letters, digits, symbols):
        for ch in group:
            if ch not in pool:
                pool.append(ch)

    # Guarantee padding characters
    for must in ['X', '_']:
        if must not in pool:
            pool.append(must)

    # Ensure exactly 49 characters
    if len(pool) < 49:
        pool.extend([' '] * (49 - len(pool)))
    pool = pool[:49]

    return [pool[i*7:(i+1)*7] for i in range(7)]

def print_matrix(matrix):
    print("\n7×7 Playfair-DK Matrix")
    for row in matrix:
        print(" ".join(row))

def locate(matrix, ch):
    for r in range(7):
        for c in range(7):
            if matrix[r][c] == ch:
                return r, c
    raise ValueError(f"Character '{ch}' not found in matrix")

# =========================================================
# PREPROCESSING
# =========================================================

def preprocess_plaintext(text):
    """Return digraphs and positions of spaces"""
    text_upper = text.upper()
    space_positions = [i for i, ch in enumerate(text_upper) if ch == ' ']

    # Remove unsupported characters except spaces
    clean_text = re.sub(r'[^A-Z0-9@#$%&*?!._+=\-]', '', text_upper)

    digraphs = []
    i = 0
    while i < len(clean_text):
        a = clean_text[i]
        b = clean_text[i+1] if i+1 < len(clean_text) else ''

        if a == b:
            digraphs.append(a + 'X')
            i += 1
        else:
            if b:
                digraphs.append(a + b)
                i += 2
            else:
                digraphs.append(a + '_')
                i += 2
    return digraphs, space_positions

def calculate_shift(k2):
    s = sum(ord(ch) for ch in k2)
    k = s % 7
    return k if k != 0 else 1

# =========================================================
# XOR HANDLING (MNEMONIC CHAR INSIDE < >)
# =========================================================

def xor_encrypt(text, k2):
    result = ''
    k2_vals = [ord(ch) for ch in k2]

    for i, ch in enumerate(text):
        val = ord(ch) ^ k2_vals[i % len(k2_vals)]
        if val < 32:
            result += f"<{chr(val)}>"
        else:
            result += chr(val)
    return result

def xor_decrypt(text, k2):
    k2_vals = [ord(ch) for ch in k2]

    # replace <char> with actual character
    def repl(m):
        return m.group(1)
    text = re.sub(r'<(.)>', repl, text)

    result = ''
    for i, ch in enumerate(text):
        result += chr(ord(ch) ^ k2_vals[i % len(k2_vals)])
    return result

# =========================================================
# ENCRYPTION
# =========================================================

def encrypt(matrix, plaintext, k2):
    digraphs, space_positions = preprocess_plaintext(plaintext)
    k = calculate_shift(k2)

    print(f"\nShift value k = {k}")
    print("\nENCRYPTION PROCESS")

    shifted_pf = ''

    for dg in digraphs:
        r1, c1 = locate(matrix, dg[0])
        r2, c2 = locate(matrix, dg[1])

        # Coordinate shift
        r1s, c1s = (r1 + k) % 7, (c1 + k) % 7
        r2s, c2s = (r2 + k) % 7, (c2 + k) % 7

        # Playfair substitution
        if r1s == r2s:
            a = matrix[r1s][(c1s + 1) % 7]
            b = matrix[r2s][(c2s + 1) % 7]
        elif c1s == c2s:
            a = matrix[(r1s + 1) % 7][c1s]
            b = matrix[(r2s + 1) % 7][c2s]
        else:
            a = matrix[r1s][c2s]
            b = matrix[r2s][c1s]

        shifted_pf += a + b

    # XOR encryption
    final_cipher = xor_encrypt(shifted_pf, k2)

    # Embed space positions at the start separated by '|'
    space_indices_str = ",".join(str(pos) for pos in space_positions)
    final_cipher_with_spaces = f"{space_indices_str}|{final_cipher}"

    print("\nPlayfair Output (before XOR):", shifted_pf)
    print("Final Ciphertext (with embedded spaces):", final_cipher_with_spaces)
    return final_cipher_with_spaces

# =========================================================
# DECRYPTION
# =========================================================

def decrypt(matrix, ciphertext, k2):
    try:
        space_part, actual_cipher = ciphertext.split('|', 1)
        space_positions = [int(x) for x in space_part.split(',') if x]
    except ValueError:
        print("Error: Ciphertext missing embedded space indices.")
        return

    print("\nDECRYPTION PROCESS")

    after_xor = xor_decrypt(actual_cipher, k2)
    print("\nAfter XOR Removal:", after_xor)

    k = calculate_shift(k2)
    digraphs = [after_xor[i:i+2] for i in range(0, len(after_xor), 2)]

    recovered = ''

    for dg in digraphs:
        r1, c1 = locate(matrix, dg[0])
        r2, c2 = locate(matrix, dg[1])

        # Reverse Playfair
        if r1 == r2:
            a = matrix[r1][(c1 - 1) % 7]
            b = matrix[r2][(c2 - 1) % 7]
        elif c1 == c2:
            a = matrix[(r1 - 1) % 7][c1]
            b = matrix[(r2 - 1) % 7][c2]
        else:
            a = matrix[r1][c2]
            b = matrix[r2][c1]

        # Reverse coordinate shift
        r1f, c1f = (locate(matrix, a)[0] - k) % 7, (locate(matrix, a)[1] - k) % 7
        r2f, c2f = (locate(matrix, b)[0] - k) % 7, (locate(matrix, b)[1] - k) % 7

        recovered += matrix[r1f][c1f] + matrix[r2f][c2f]

    print("Recovered Plaintext (with padding):", recovered)

    # Remove X and _ (padding)
    cleaned = recovered.replace('X', '').replace('_', '')

    # Reinsert spaces
    for pos in space_positions:
        if pos <= len(cleaned):
            cleaned = cleaned[:pos] + ' ' + cleaned[pos:]

    print("Final Plaintext (with spaces restored):", cleaned)
    return cleaned

# =========================================================
# MAIN MENU
# =========================================================

while True:
    print("\n=== PLAYFAIR-DK CIPHER ===")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("Select option: ")

    if choice == '3':
        break
    if choice not in ['1', '2']:
        print("Invalid choice")
        continue

    key1 = input("Enter Key1 (Primary Key): ")
    if key1 == '0': break
    key2 = input("Enter Key2 (Secondary Key): ")
    if key2 == '0': break

    matrix = build_matrix(key1)
    print_matrix(matrix)

    if choice == '1':
        pt = input("Enter Plaintext (sentence supported): ")
        encrypt(matrix, pt, key2)
    else:
        ct = input("Enter Ciphertext (with embedded spaces): ")
        decrypt(matrix, ct, key2)
