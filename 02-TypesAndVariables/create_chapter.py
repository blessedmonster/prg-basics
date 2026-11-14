import os
import subprocess

FOLDER = "02-TypesAndVariables"
COMMIT_MSG = "Add all 02-TypesAndVariables exercises"

files = {
    # --- 1. Interactive and Script Modes ---
    "bmi.py": '''height = input('Enter your height in cm: ')
weight = input('Enter your weight in kg: ')
height = int(height)
weight = int(weight)
bmi = weight / (height / 100) ** 2
bmi = round(bmi, 2)
print('Your BMI is', bmi)
print('Check on the Internet if your BMI is ok!!')
''',

    "dice.py": '''import random

print("Dice rolling simulator")
for i in range(5):
    dice_roll = random.randint(1, 6)
    print(dice_roll, end=" ")
print()
''',

    # --- 3. Variables ---
    "uni2-3-2.py": '''number1 = 71
number2 = 14
number3 = 25
result = number1 + number2 + number3
print('Number 1: ', number1)
print('Number 2: ', number2)
print('Number 3: ', number3)
print('The result of summation: ', result)
''',

    "uni2-3-3.py": '''x = 7
y = 34
z = 0
print("Before swapping: x=", x, "y=", y)

z = x
x = y
y = z

print("After swapping: x=", x, "y=", y)
''',

    "uni2-3-4.py": '''speed_kmh = 70
speed_ms = speed_kmh / 3.6
print(speed_kmh, "km/h = ", round(speed_ms, 2), "m/s")
''',

    "uni2-3-5.py": '''import math

a = 5
b = 8
diagonal = math.sqrt(a**2 + b**2)
print('Diagonal length:', diagonal)
''',

    "uni2-3-6.py": '''import math

h = float(input('Enter height in meters: '))
d = 3.57 * math.sqrt(h)
print(f'Distance to the horizon: {d:.2f} km')
''',

    "uni2-3-7.py": '''total = 8000000000
north = 7200000000
south = total - north

print("World population: ", total)
print("Northern Hemisphere: ", north)
print("Northern Hemisphere in %: ", north / total * 100)
print("Southern Hemisphere: ", south)
print("Southern Hemisphere in %: ", south / total * 100)
''',

    "uni2-3-8.py": '''math = 5
art = 4
music = 5
history = 3
average = (math + art + music + history) / 4
print("Average grade is", average)
''',

    # --- 4. Output Formatting ---
    "uni2-4-1.py": '''name = "Adam"
age = 20
height = 180
print(f"My name is {name}.")
print(f"I am {age} years old, and my height is {height} cm.")
print(f"In 6 years I will be {age + 6} years old.")
''',

    "uni2-4-2.py": '''father_income = 5450
mother_income = 4920
family_members = 5
total_income = father_income + mother_income
income_per_person = total_income / family_members
print(f'Total family income is {total_income}, and income per person is {income_per_person:.2f}')
''',

    "uni2-4-3.py": '''a = 3
b = 5
print(f'{a}+{b}={a + b}')
print(f'{a}-{b}={a - b}')
print(f'{a}*{b}={a * b}')
print(f'{a}/{b}={a / b}')
''',

    # --- 5. Data Input ---
    "uni2-5-1.py": '''first_name = input('Enter your first name: ')
last_name = input('Enter your last name: ')
full_name = first_name + ' ' + last_name
print(f'Your first name is {first_name} and your last name is {last_name}')
print(f'And your full name is {full_name}')
''',

    "uni2-5-2.py": '''cube_side_string = input('Enter cube side: ')
cube_side = int(cube_side_string)
cube_volume = cube_side ** 3
cube_surface_area = 6 * (cube_side ** 2)
print(f'The volume of a cube with side {cube_side} is {cube_volume}')
print(f'The surface area of a cube with side {cube_side} is {cube_surface_area}')
''',

    "uni2-5-3.py": '''a = int(input('a='))
b = int(input('b='))
c = int(input('c='))
volume = a * b * c
surface_area = 2 * (a * b + a * c + b * c)
print(f'Volume: {volume}')
print(f'Surface area: {surface_area}')
''',

    "uni2-5-4.py": '''amount = float(input('Enter amount: '))
vat = amount * 0.23
print(f'Amount  : {amount:.2f}')
print(f'VAT 23% : {vat:.2f}')
''',

    "uni2-5-5.py": '''price = float(input('Enter price: '))
discount = float(input('Enter discount %: '))
reduction = price * (discount / 100)
discounted_price = price - reduction
print(f'Price with discount: {discounted_price:.2f}')
print(f'Reduction: {reduction:.2f}')
''',

    # --- 6. String Operations ---
    "uni2-6-1.py": '''name = 'Anna'
surname = 'May'
characters_in_name = len(name)
print(f'Your name has {characters_in_name} characters')
print(f'Your surname has {len(surname)} characters')
print(f'Your full name has {len(name + " " + surname)} characters')
''',

    "uni2-6-2.py": '''name = 'George'
surname = 'Washington'
print(name[0] + surname[0])
''',

    "uni2-6-3.py": '''university = "Krakow University of Economics"
words = university.split()
abbr = words[0][0] + words[1][0] + words[3][0]
print(abbr)
''',

    "uni2-6-4.py": '''employee = "Mr. John May, born on 1998-02-16"
print(f'Name: {employee[4:8]}')
print(f'Surname: {employee[9:12]}')
print(f'Born: {employee[22:32]}')
print(f'Initials: {employee[4]}{employee[9]}')
''',

    "uni2-6-5.py": '''phone = input('Enter phone number: ')
formatted = f'{phone[0:3]}-{phone[3:6]}-{phone[6:9]}'
print(f'Phone number: {formatted}')
''',

    "uni2-6-6.py": '''for ch in ['a', 'b', 'z', 'A', 'B', 'Z', '1', '=', '+', '€']:
    print(f'{ch} {ord(ch)}')
''',

    "uni2-6-7.py": '''name = 'John'
for letter in name:
    print(f'The letter {letter} has a code {ord(letter)}')
''',

    "uni2-6-8.py": '''first = input('Enter first letter: ')
last = input('Enter last letter: ')
first_letter_code = ord(first)
last_letter_code = ord(last)
number_of_letters = max(0, abs(last_letter_code - first_letter_code) - 1)
print(f'Between {first} and {last} is {number_of_letters} letters')
''',

    "uni2-6-9.py": '''print(chr(67), chr(111), chr(111), chr(108), chr(33), sep='')
''',

    "uni2-6-10.py": '''movie = "The Lord of the Rings: The Return of the King"

print('Number of characters: ', len(movie))
print('Title in capital letters: ', movie.upper())
print('Title in small letters: ', movie.lower())
print('Occurrences of "e": ', movie.count('e'))
print('Position of "Lord": ', movie.find('Lord'))
print('Position of "dragon": ', movie.find('dragon'))
''',

    # --- 7. Binary Operations ---
    "uni2-7-1.py": '''age = int(input('Enter age: '))
no_tax = age <= 26
print(f'Exemption from paying taxes: {no_tax}')
''',

    "uni2-7-2.py": '''password = input('Enter password: ')
password_ok = len(password) >= 8
print(f'Password length is valid: {password_ok}')
''',

    "uni2-7-3.py": '''number = int(input('Enter number: '))
even = number % 2 == 0
print(f'Number is even: {even}')
''',

    "uni2-7-4.py": '''import math

circumference = float(input('Enter tree circumference in cm: '))
diameter = circumference / math.pi
can_cut = diameter >= 50
print(f'Tree can be cut down: {can_cut}')
''',

    "uni2-7-5.py": '''car_number = input('Enter car registration number: ')
is_krakow = car_number[0:2] == "KR" or car_number[0:2] == "KK"
print(f'Car is from Krakow: {is_krakow}')
''',

    "uni2-7-6.py": '''speed = int(input('Enter vehicle speed: '))
speed_valid = 40 <= speed <= 140
print(f'Speed is valid: {speed_valid}')
''',

    "uni2-7-7.py": '''import random

random_number = random.randint(5, 10)
print(random_number)
''',

    "uni2-7-8.py": '''import random

dice_roll_1 = random.randint(1, 6)
dice_roll_2 = random.randint(1, 6)
dice_roll_3 = random.randint(1, 6)
total = dice_roll_1 + dice_roll_2 + dice_roll_3
print(f'Rolls: {dice_roll_1}, {dice_roll_2}, {dice_roll_3} | Sum: {total}')
''',

    "uni2-7-9.py": '''import random

dice = random.randint(1, 6)
is_special = dice == 1 or dice == 6
print(f'Dice rolled: {dice}')
print(f'Special number (1 or 6): {is_special}')
''',

    "uni2-7-10.py": '''import random

computer = random.randint(1, 6)
you = int(input('Guess the dice number (1-6): '))
won = computer == you
print(f'Computer rolled: {computer}')
print(f'You won: {won}')
''',

    # --- 8. Practice Makes Perfect ---
    "uni2-8-2.py": '''r = float(input('Enter radius: '))
pi = 3.14
area = pi * r ** 2
circumference = 2 * pi * r
print(f'Circumference = {circumference:.2f}, area = {area:.2f}')
''',

    "uni2-8-3.py": '''# Read temperature in Celsius from the keyboard
celsius = float(input('Enter temperature in Celsius: '))

# Convert Celsius to Kelvin and Fahrenheit
kelvin = celsius + 273.15
fahrenheit = (celsius * 9 / 5) + 32

# Print results
print(f'Kelvin: {kelvin:.2f} K')
print(f'Fahrenheit: {fahrenheit:.2f} F')
''',

    "uni2-8-4.py": '''cm = 170
total_inches = round(cm / 2.54)
feet = total_inches // 12
inches = total_inches % 12
print(f'I am {cm}cm tall, i.e. {feet} feet and {inches} inches')
''',

    "uni2-8-5.py": '''swift = input('Enter SWIFT code: ')
print(f'Bank Code: {swift[0:4]}')
print(f'Country Code: {swift[4:6]}')
''',

    "uni2-8-6.py": '''distance = int(input('Enter distance in km: '))
fuel_price = float(input('Enter fuel price per liter: '))
fuel_consumption = float(input('Enter fuel consumption per 100 km: '))

total_fuel_consumption = (distance / 100) * fuel_consumption
total_cost = total_fuel_consumption * fuel_price

print(f'Total fuel consumed: {total_fuel_consumption:.2f} liters')
print(f'Total transport cost: {total_cost:.2f}')
''',

    "uni2-8-7.py": '''number = int(input('Enter number: '))
print(f'Binary number: {bin(number)}')
print(f'Hexadecimal number: {hex(number)}')
'''
}

os.makedirs(FOLDER, exist_ok=True)
for filename, content in files.items():
    with open(os.path.join(FOLDER, filename), "w", encoding="utf-8") as f:
        f.write(content)

print(f"Created {len(files)} files in {FOLDER}/")

subprocess.run(["git", "add", FOLDER], check=True)
subprocess.run(["git", "commit", "-m", COMMIT_MSG], check=True)
subprocess.run(["git", "push"], check=True)
print("Committed and pushed to GitHub!")

os.remove(__file__)
print("Cleaned up setup script automatically.")