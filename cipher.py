def generate_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    used = set()

    for char in key:
        if char.isalpha() and char not in used:
            matrix.append(char)
            used.add(char)

    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  
        if char not in used:
            matrix.append(char)
            used.add(char)

    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col

def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = ''.join(filter(str.isalpha, text))

    result = ""
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                result += a + "X"
                i += 1
            else:
                result += a + b
                i += 2
        else:
            result += a + "X"
            i += 1

    return result

def encrypt_playfair(matrix, text):
    cipher = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]

        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)

        if row1 == row2:
            cipher += matrix[row1][(col1 + 1) % 5]
            cipher += matrix[row2][(col2 + 1) % 5]

        elif col1 == col2:
            cipher += matrix[(row1 + 1) % 5][col1]
            cipher += matrix[(row2 + 1) % 5][col2]

        else:
            cipher += matrix[row1][col2]
            cipher += matrix[row2][col1]

    return cipher

key = input("Enter Key: ")
message = input("Enter Message: ")

matrix = generate_matrix(key)

print("\nPlayfair Matrix:")
for row in matrix:
    print(" ".join(row))

prepared_text = prepare_text(message)
ciphertext = encrypt_playfair(matrix, prepared_text)

print("\nPrepared Text:", prepared_text)
print("Cipher Text:", ciphertext)