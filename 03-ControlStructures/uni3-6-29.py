n = int(input('Enter number of primes N: '))
primes = []
candidate = 2

while len(primes) < n:
    is_prime = True
    for i in range(2, int(candidate ** 0.5) + 1):
        if candidate % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(str(candidate))
    candidate += 1

print('Prime numbers:', ' '.join(primes))
