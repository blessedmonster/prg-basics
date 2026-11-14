import os
import subprocess

FOLDER = "03-ControlStructures"
COMMIT_MSG = "Add all 03-ControlStructures exercises"

files = {
    # --- 1. Decision Statement ---
    "uni3-1-3.py": '''speed_limit = 140
car_speed = int(input('Enter car speed (km/h): '))

if car_speed > speed_limit:
    print(f'Your speed is {car_speed}km/h')
    print('Warning: speed limit exceeded!!')
''',

    "uni3-1-4.py": '''account_balance = 500
total_payment = float(input('Enter total payment: '))

if total_payment <= account_balance:
    print('Payment completed')
else:
    print('No funds')
''',

    "uni3-1-5.py": '''total_tasks = 20
tasks_ok = int(input('Enter correctly completed tasks: '))
test_passed = False

if tasks_ok >= total_tasks * 0.5:
    test_passed = True

if test_passed:
    print('Congratulations! You passed the test.')
else:
    print('Unfortunately, you failed the test.')
''',

    "uni3-1-6.py": '''number = int(input('Enter number: '))

if number % 2 == 0:
    print(f'{number} is even')
else:
    print(f'{number} is odd')
''',

    "uni3-1-7.py": '''basic_salary = 5000
total_salary = 0
bonus = 0.15
is_bonus = input('Does the employee receive a bonus? (Y/N): ') == 'Y'

if is_bonus:
    total_salary = basic_salary * (1 + bonus)
else:
    total_salary = basic_salary

print(f'Basic salary: {basic_salary}')
print(f'Bonus included? {is_bonus}')
print(f'Total salary: {total_salary}')
''',

    # --- 2. Multiple Conditions ---
    "uni3-2-2.py": '''size = input('Enter size symbol: ')

if size == 'S':
    print('S: Small size')
elif size == 'M':
    print('M: Medium size')
elif size == 'L':
    print('L: Large size')
elif size == 'XL':
    print('XL: Extra large size')
else:
    print('Incorrect symbol')
''',

    "uni3-2-3.py": '''driving_mode = input('Enter driving mode (A/M/E): ')
distance = int(input('Enter distance in km: '))

if driving_mode == 'A':
    fuel_consumption = 7
elif driving_mode == 'M':
    fuel_consumption = 9
elif driving_mode == 'E':
    fuel_consumption = 6
else:
    fuel_consumption = 0

total_consumption = (distance / 100) * fuel_consumption
print(f'Total fuel consumption over a distance of {distance} km in driving mode {driving_mode} is {total_consumption} liters')
''',

    "uni3-2-4.py": '''number1 = float(input('Enter first number: '))
number2 = float(input('Enter second number: '))
operator = input('Enter operator (+, -, *, /): ')

if operator == '+':
    result = number1 + number2
elif operator == '-':
    result = number1 - number2
elif operator == '*':
    result = number1 * number2
elif operator == '/':
    result = number1 / number2
else:
    result = 'Invalid operator'

print(f'{number1} {operator} {number2} = {result}')
''',

    "uni3-2-5.py": '''month = int(input('Enter month number (1..12): '))

if month >= 10:
    quarter = 4
elif month >= 7:
    quarter = 3
elif month >= 4:
    quarter = 2
else:
    quarter = 1

print(f'Month {month} is in quarter {quarter}')
''',

    "uni3-2-6.py": '''number = float(input('Enter number: '))

if number > 0:
    print(f'Number {number} is positive')
elif number < 0:
    print(f'Number {number} is negative')
else:
    print('Number is 0')
''',

    # --- 3. Logical Operators ---
    "uni3-3-2.py": '''login = 'joe'
password = 'abcd'
entered_login = input('Login: ')
entered_password = input('Password: ')

if login == entered_login and password == entered_password:
    print('You are logged in')
else:
    print('Incorrect login or password!!')
''',

    "uni3-3-3.py": '''age = int(input('Enter your age: '))

if age < 18 or age >= 65:
    print('Eligible for discount')
else:
    print('Not eligible for discount')
''',

    "uni3-3-4.py": '''x = int(input('Enter first number: '))
y = int(input('Enter second number: '))

if not x < 0 or not y < 0:
    print(f'At least one of the numbers {x} and {y} is not negative')
else:
    print(f'Both numbers {x} and {y} are negative')
''',

    "uni3-3-5.py": '''month = int(input('Enter month number (1..12): '))

if month in (1, 3, 5, 7, 8, 10, 12):
    days = 31
elif month in (4, 6, 9, 11):
    days = 30
else:
    days = 28

print(f'Month {month} has {days} days')
''',

    "uni3-3-6.py": '''month = int(input('Enter month number (1..12): '))
day = int(input('Enter the day number of the month: '))
day_ok = False

if month in (1, 3, 5, 7, 8, 10, 12):
    if 1 <= day <= 31:
        day_ok = True
elif month in (4, 6, 9, 11):
    if 1 <= day <= 30:
        day_ok = True
elif month == 2:
    if 1 <= day <= 28:
        day_ok = True

message = f'Day {day} for the month {month}'
if day_ok:
    print(f'{message} is correct')
else:
    print(f'{message} is incorrect')
''',

    # --- 4. Iteration Over a Sequence ---
    "uni3-4-3.py": '''for i in range(6):
    print('Practice makes perfect!')
''',

    "uni3-4-4.py": '''university = 'Krakow University of Economics'
university_expanded = ''

for char in university:
    university_expanded = university_expanded + char + ' '

print(university)
print(university_expanded.strip())
''',

    "uni3-4-5.py": '''plain_text = 'The early bird catches the worm'
encrypted_text = ''

for char in plain_text:
    if char.isalpha():
        base = ord('A') if char.isupper() else ord('a')
        encrypted_text += chr((ord(char) - base + 1) % 26 + base)
    else:
        encrypted_text += char

print(plain_text)
print(encrypted_text)
''',

    "uni3-4-6.py": '''total = 0

for i in range(5, 11):
    total += i

print(f'Sum is {total}')
''',

    "uni3-4-7.py": '''total = 0

for i in range(1, 11):
    if i % 2 != 0:
        continue
    total += i

print(f'Sum of even numbers in the range <1,10> is {total}')
''',

    "uni3-4-8.py": '''for i in range(1, 11):
    print(f'1/{i} = {1 / i}')
''',

    # --- 5. Conditional Iteration ---
    "uni3-5-3.py": '''name = ''

while name == '':
    name = input('Enter your name: ')

print(f'Hello {name}')
''',

    "uni3-5-4.py": '''import random

number_to_guess = random.randint(1, 100)
user_guess = 0

print("Guess the number between 1 and 100!")

while user_guess != number_to_guess:
    user_guess = int(input("Enter your guess: "))

    if user_guess < number_to_guess:
        print("Too low! Try again.")
    elif user_guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
''',

    "uni3-5-5.py": '''total_sum = 0
count = 0

while True:
    number = int(input("Enter a number (0 to stop): "))
    if number == 0:
        break
    total_sum += number
    count += 1

mean = total_sum / count if count > 0 else 0
print(f"The total sum of the numbers is: {total_sum}")
print(f"The arithmetic mean is: {mean}")
''',

    "uni3-5-6.py": '''N = 10
sum_even = 0
i = 1

while i <= N:
    if i % 2 == 0:
        sum_even += i
    i += 1

print(f"The sum of even numbers from 1 to {N} is: {sum_even}")
''',

    "timer.py": '''import time

countdown = int(input("Enter number of seconds: "))
words = {5: "five", 4: "four", 3: "three", 2: "two", 1: "one"}

while countdown > 0:
    print(words.get(countdown, countdown))
    time.sleep(1)
    countdown -= 1

print("Time's up!")
''',

    "atm.py": '''balance = 1000
pin = '1111'

while True:
    print("\\nATM Menu:")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check PIN")
    print("5. Change PIN")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == '1':
        print(f"Your current balance is: €{balance}")
    elif choice == '2':
        amount = float(input("Enter the amount to deposit: "))
        balance += amount
        print(f"€{amount} has been deposited. New balance: €{balance}")
    elif choice == '3':
        amount = float(input("Enter the amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print(f"€{amount} has been withdrawn. New balance: €{balance}")
        else:
            print("Insufficient balance.")
    elif choice == '4':
        entered = input("Enter PIN to verify: ")
        print("PIN is correct." if entered == pin else "Incorrect PIN.")
    elif choice == '5':
        new_pin = input("Enter new 4-digit PIN: ")
        if len(new_pin) == 4 and new_pin.isdigit():
            pin = new_pin
            print("PIN successfully changed.")
        else:
            print("Invalid PIN. Must be exactly 4 digits.")
    elif choice == '6':
        print("Exiting... Thank you for using the ATM!")
        break
    else:
        print("Invalid option. Please try again.")
''',

    # --- 6. Practice Makes Perfect ---
    "vowels.py": '''text = "This is a sample text."
vowels = "aeiouAEIOU"
vowel_count = 0
i = 0

while i < len(text):
    if text[i] in vowels:
        vowel_count += 1
    i += 1

print(f"The number of vowels in the text is: {vowel_count}")
''',

    "uni3-6-3.py": '''light_switch1 = False
light_switch2 = False
bulbs_on = 0

if light_switch1:
    bulbs_on += 1
if light_switch2:
    bulbs_on += 2

print(f'Number of bulbs lit: {bulbs_on}')
''',

    "uni3-6-4.py": '''new_password = input('Enter new password: ')
if len(new_password) < 12:
    print('Password too short (min. 12 chars)')
else:
    print('Password accepted')
''',

    "uni3-6-5.py": '''temperature = int(input('Enter temperature: '))

if temperature > 35:
    print("It is extremely hot")
elif temperature > 30:
    print("It is hot")
elif temperature >= 15:
    print("It is warm")
elif temperature >= 0:
    print("It is cold")
else:
    print("Warning, frost")
''',

    "uni3-6-6.py": '''hours = int(input('Enter number of parking hours: '))

if 1 <= hours <= 2:
    fee = 5
elif 3 <= hours <= 6:
    fee = 15
elif hours > 6:
    fee = 20
else:
    fee = 0

print(f'Parking fee: {fee} PLN')
''',

    "uni3-6-7.py": '''age = int(input('Enter your age: '))

if age < 13:
    group = 'Child'
elif age <= 19:
    group = 'Teen'
elif age <= 64:
    group = 'Adult'
else:
    group = 'Senior'

print(f'Age group: {group}')
''',

    "uni3-6-8.py": '''person1_name = input('Enter first person name: ')
person1_age = int(input('Enter first person age: '))
person2_name = input('Enter second person name: ')
person2_age = int(input('Enter second person age: '))

if person1_age >= 18 and person2_age >= 18:
    print(f'Both {person1_name} and {person2_name} are adults')
else:
    print(f'Either {person1_name} or {person2_name} is not an adult')
''',

    "uni3-6-9.py": '''name = input('Enter name: ')
if name.endswith('a'):
    print(f'{name} -- Polish female name')
''',

    "uni3-6-10.py": '''human_years = int(input("Enter the dog's age in human years: "))

if human_years <= 2:
    dog_years = human_years * 10.5
else:
    dog_years = 21 + (human_years - 2) * 4

print(f"The dog's age in dog's years is {int(dog_years)} years.")
''',

    "uni3-6-11.py": '''current_price = 140.00
previous_price = 200.00

print(f'Current product price: {current_price:.2f}')
print(f'Previous product price: {previous_price:.2f}')

reduction = ((previous_price - current_price) / previous_price) * 100
if reduction >= 10:
    print('Buy the product!!')
    print(f'Product price reduced by {int(reduction)}%')
''',

    "uni3-6-12.py": '''count = int(input('Number of products purchased: '))
price = float(input('Product price: '))

if count <= 2:
    total = count * price
else:
    total = (2 * price) + ((count - 2) * price * 0.75)

print(f'Amount to pay: {total:.2f}')
''',

    "uni3-6-13.py": '''car_speed = int(input('Enter car speed: '))
speed_limit_min = 40
speed_limit_max = 140

if car_speed < speed_limit_min or car_speed > speed_limit_max:
    print('Warning: invalid car speed!!')
''',

    "uni3-6-14.py": '''facebook = True
twitter = False
instagram = True

if (facebook + twitter + instagram) >= 2:
    print('You are a good influencer!')
''',

    "uni3-6-15.py": '''ean = input('Enter EAN-13 article number: ')

if len(ean) == 13 and ean.isdigit():
    print('Article number is correct')
    if ean.startswith('590'):
        print('Article manufactured in Poland')
else:
    print('Invalid EAN-13 number')
''',

    "uni3-6-16.py": '''total_washing_time = 0
program = input('Select washing program: (j)acket, (u)nderwear, (s)hoes: ')
extra_rinse = input('Extra rinse? (y/n): ')
extra_spin = input('Extra spin? (y/n): ')

if program == 'j':
    total_washing_time += 40
elif program == 'u':
    total_washing_time += 70
elif program == 's':
    total_washing_time += 20

if extra_rinse == 'y':
    total_washing_time += 15
if extra_spin == 'y':
    total_washing_time += 9

print(f'Total washing time: {total_washing_time} minutes')
''',

    "uni3-6-17.py": '''time_24 = input('Enter time (24-hour format): ')
hours_str, minutes_str = time_24.split(':')
hours = int(hours_str)

suffix = 'am' if hours < 12 else 'pm'
display_hour = hours % 12
if display_hour == 0:
    display_hour = 12

print(f'Time in 12-hour format: {display_hour}:{minutes_str}{suffix}')
''',

    "uni3-6-18.py": '''x = float(input('x = '))
y = float(input('y = '))

if x == 0 and y == 0:
    print('Point P(0,0) is located at the origin of the coordinate system')
elif x == 0:
    print(f'Point P({x},{y}) is located on the Y axis')
elif y == 0:
    print(f'Point P({x},{y}) is located on the X axis')
elif x > 0 and y > 0:
    print(f'Point P({x},{y}) is in the first quadrant of the coordinate system')
elif x < 0 and y > 0:
    print(f'Point P({x},{y}) is in the second quadrant of the coordinate system')
elif x < 0 and y < 0:
    print(f'Point P({x},{y}) is in the third quadrant of the coordinate system')
else:
    print(f'Point P({x},{y}) is in the fourth quadrant of the coordinate system')
''',

    "uni3-6-19.py": '''print('SURVEY')
q1 = input('Are you interested in computer science? (y/n): ').lower() == 'y'
q2 = input('Do you like playing computer games? (y/n): ').lower() == 'y'
q3 = input('Do you have an Instagram account? (y/n): ').lower() == 'y'

print('\\nSURVEY RESULTS')
print(f'Interested in computer science: {"Yes" if q1 else "No"}')
print(f'Playing computer games: {"Yes" if q2 else "No"}')
print(f'Has an Instagram account: {"Yes" if q3 else "No"}')
''',

    "uni3-6-20.py": '''decimal = int(input('Enter decimal number: '))
n = decimal
remainders = []

if n == 0:
    remainders.append('0')
while n > 0:
    remainders.append(str(n % 2))
    n //= 2

binary = ''.join(reversed(remainders))
print(f'{decimal}(10) = {binary}(2)')
''',

    "uni3-6-21.py": '''amount = int(input('Enter the amount in PLN: '))
c5 = amount // 5
rem = amount % 5
c2 = rem // 2
c1 = rem % 2

print(f'The amount of PLN {amount} in coins:')
print(f'5 PLN coins: {c5}')
print(f'2 PLN coins: {c2}')
print(f'1 PLN coins: {c1}')
''',

    "uni3-6-22.py": '''output = []
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        output.append('BINGO')
    elif i % 3 == 0:
        output.append('THREE')
    elif i % 5 == 0:
        output.append('FIVE')
    else:
        output.append(str(i))

print(' '.join(output))
''',

    "uni3-6-23.py": '''num = int(input('Enter number: '))
for i in range(1, 11):
    print(f'{num} x {i} = {num * i}')
''',

    "uni3-6-24.py": '''for i in range(1, 6):
    print('* ' * i)
for i in range(4, 0, -1):
    print('* ' * i)
''',

    "uni3-6-25.py": '''for i in range(1, 10):
    print(str(i) * i)
''',

    "uni3-6-26.py": '''correct_pin = '0805'
attempts = 0

while attempts < 3:
    entered = input('Enter the PIN code: ')
    if entered == correct_pin:
        print('PIN correct!')
        break
    print('Incorrect...')
    attempts += 1
else:
    print('Sorry, your payment card has been blocked.')
''',

    "uni3-6-27.py": '''i = 6
while i >= 0:
    j = 1
    while j <= 3:
        print(f'{i + j}', end=' ')
        j += 1
    print()
    i -= 3
''',

    "uni3-6-28.py": '''a, b = 0, 1
fib = []
for _ in range(20):
    fib.append(str(a))
    a, b = b, a + b

print(' '.join(fib))
''',

    "uni3-6-29.py": '''n = int(input('Enter number of primes N: '))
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
''',

    "uni3-6-30.py": '''for row in range(1, 8):
    nums = [str(row + col * 7) for col in range(7)]
    print(' '.join(nums))
''',

    "uni3-6-31.py": '''import random

numbers = [str(random.randint(5, 10)) for _ in range(20)]
print(' '.join(numbers))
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

# Self-delete this helper script so your workspace stays clean
os.remove(__file__)
print("Cleaned up setup script automatically.")