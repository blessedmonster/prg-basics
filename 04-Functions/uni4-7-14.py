def f(number1, number2, operator):
    ops = {
        '+': number1 + number2,
        '-': number1 - number2,
        '*': number1 * number2,
        '%': number1 % number2,
        '**': number1 ** number2
    }
    return ops.get(operator)

print(f(2, 3, "+"))
print(f(2, 3, "%"))
print(f(2, 3, "**"))
print(f(2, 3, "*"))
print(f(2, 3, "-"))
