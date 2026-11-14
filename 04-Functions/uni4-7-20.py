def f(n):
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if all(candidate % i != 0 for i in range(2, int(candidate ** 0.5) + 1)):
            count += 1
    return candidate

print(f(1))
print(f(5))
