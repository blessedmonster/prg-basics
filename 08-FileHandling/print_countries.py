with open('countries.txt', 'r') as file:
    count = 1
    for line in file:
        print(f"{count}.{line}")
        count += 1