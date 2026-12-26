name = input("put your name: ")
surname = input("put your surname: ")

initials = lambda name,surname: f"{name[0]}.{surname[0]}."

result = initials(name,surname)
print(f"your initials are {result}")