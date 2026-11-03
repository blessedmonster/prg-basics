plain_text = 'The early bird catches the worm'
encrypted_text = ''

for char in plain_text:
    # read the character's code (use ord())
    plain_text_char_code = ord(char)
# add one to the character's code
    encrypted_text_char_code = plain_text_char_code + 1
    # replace new character code with its
    # corresponding character (use chr())
    encrypted_text_char = chr(encrypted_text_char_code)
    # add encrypted character to encrypted text
    encrypted_text = encrypted_text + encrypted_text_char

print(plain_text)
print(encrypted_text)