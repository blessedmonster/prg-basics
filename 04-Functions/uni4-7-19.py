def f(number):
    s = str(abs(number))
    return sum(int(d) for d in s if s.count(d) > 1)

print(f(1027))
print(f(230335))
print(f(513553007))
