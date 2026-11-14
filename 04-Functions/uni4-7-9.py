def f(number, even):
    total = 0
    for ch in str(abs(number)):
        d = int(ch)
        if (even and d % 2 == 0) or (not even and d % 2 != 0):
            total += d
    return total

print(f(3124, True))
print(f(3124, False))
print(f(20576, False))
print(f(20576, True))
print(f(13115, True))
