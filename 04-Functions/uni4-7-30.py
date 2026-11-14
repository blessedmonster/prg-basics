def sum_natural(n):
    if n <= 1:
        return n
    return n + sum_natural(n - 1)

print("Sum of natural numbers <1,10>:", sum_natural(10))
