def f(binary_number):
    return bool(binary_number) and all(ch in ('0', '1') for ch in binary_number)

print(f("101101"))
print(f("1311a10100"))
