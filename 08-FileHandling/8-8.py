with open('pets.txt', 'r') as file:
    content = file.read()
count = 0
content_split = content.split()
for i in content_split:
    count += 1
    
print(content)
print("The amount of words:", count)