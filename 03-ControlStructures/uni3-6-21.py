amount = int(input('Enter the amount in PLN: '))
c5 = amount // 5
rem = amount % 5
c2 = rem // 2
c1 = rem % 2

print(f'The amount of PLN {amount} in coins:')
print(f'5 PLN coins: {c5}')
print(f'2 PLN coins: {c2}')
print(f'1 PLN coins: {c1}')
