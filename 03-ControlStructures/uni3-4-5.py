plain_text = 'The early bird catches the worm'
encrypted_text = ''

for char in plain_text:
    if char.isalpha():
        base = ord('A') if char.isupper() else ord('a')
        encrypted_text += chr((ord(char) - base + 1) % 26 + base)
    else:
        encrypted_text += char

print(plain_text)
print(encrypted_text)
