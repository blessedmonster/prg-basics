output = []
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        output.append('BINGO')
    elif i % 3 == 0:
        output.append('THREE')
    elif i % 5 == 0:
        output.append('FIVE')
    else:
        output.append(str(i))

print(' '.join(output))
