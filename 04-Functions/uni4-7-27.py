def f(product_code):
    digits = [int(d) for d in product_code[:3]]
    return sum(digits) % 7 == int(product_code[3])

print(f("1082"))
print(f("2035"))
print(f("1114"))
print(f("7071"))
