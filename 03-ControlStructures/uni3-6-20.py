decimal = int(input('Enter decimal number: '))
n = decimal
remainders = []

if n == 0:
    remainders.append('0')
while n > 0:
    remainders.append(str(n % 2))
    n //= 2

binary = ''.join(reversed(remainders))
print(f'{decimal}(10) = {binary}(2)')
