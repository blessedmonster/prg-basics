import random

numbers = [str(random.randint(5, 10)) for _ in range(20)]
print(' '.join(numbers))
