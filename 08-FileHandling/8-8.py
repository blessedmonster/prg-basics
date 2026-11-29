def read_from_file(name):
   with open(name, 'r') as file:
      content = file.read()
   return content

file_content = read_from_file('pets.txt')

print(file_content)

words = file_content.split()

word_count = len(words)
print(f"NUMBER OF WORDS: {word_count}")