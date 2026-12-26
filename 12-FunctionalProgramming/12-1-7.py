n1 = int(input("Put first number here: "))

is_int_even = lambda n: n // 2 == 0

result = is_int_even(n1)
print(f"Your number is {n1} and it's {result}")