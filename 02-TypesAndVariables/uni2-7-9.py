import random

dice = random.randint(1, 6)
is_special = dice == 1 or dice == 6
print(f'Dice rolled: {dice}')
print(f'Special number (1 or 6): {is_special}')
