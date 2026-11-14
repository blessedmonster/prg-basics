import os
import subprocess

FOLDER = "04-Functions"
os.makedirs(FOLDER, exist_ok=True)

files = {
    "uni4-2-1.py": '''max_number = max(7, 5, 6, 3, 8, 2)
print('Max number of 7,5,6,3,8,2 is', max_number)

min_number = min(4, 7, 2, 3, 9, 8)
print('Min number of 4,7,2,3,9,8 is', min_number)

str_length = len("computer science")
print('The number of characters in "computer science" is', str_length)

letter = input('Enter a letter: ')
print('Letter read from the keyboard is', letter)

number_from_str = int("20303")
print('Number representing "20303" is', number_from_str)

binary_str = bin(304)
print('Binary string representing 304 is', binary_str)

hex_str = hex(304)
print('Hexadecimal string representing 304 is', hex_str)

euro_unicode = ord('€')
print('Unicode code of the € sign is', euro_unicode)

abs_value = abs(-17)
print('Absolute value of -17 is', abs_value)
''',

    "uni4-3-1.py": '''import math

square_root = math.sqrt(7)
print('A square root of 7 is', square_root)

nat_log = math.log(5)
print('Natural logarithm of 5 is', nat_log)

sine_90 = math.sin(math.radians(90))
print('Sine of 90 degrees is', sine_90)
''',

    "uni4-3-2.py": '''import random

dice_roll = random.randint(1, 6)
print('Dice roll result:', dice_roll)
''',

    "uni4-4-3.py": '''import math

def triangle_area(a, b, c):
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area

print('The area of a triangle with sides 3, 4, 5 is', triangle_area(3, 4, 5))
print('The area of a triangle with sides 5, 12, 13 is', triangle_area(5, 12, 13))
print('The area of a triangle with sides 7, 24, 25 is', triangle_area(7, 24, 25))

a = float(input('Enter side a: '))
b = float(input('Enter side b: '))
c = float(input('Enter side c: '))
print(f'The area of a triangle with sides {a}, {b}, {c} is {triangle_area(a, b, c)}')
''',

    "uni4-4-4.py": '''def sum_digits(number):
    number = abs(number)
    total = 0
    for digit in str(number):
        total += int(digit)
    return total

any_number = int(input('Enter integer number: '))
result = sum_digits(any_number)
print(f'The sum of the digits in the number {any_number} is {result}')
''',

    "uni4-4-5.py": '''def pts_to_grade(points):
    if points >= 18:
        return 'Excellent'
    elif points >= 14:
        return 'Good'
    elif points >= 10:
        return 'Satisfactory'
    return 'Fail'

test_result = 15
final_grade = pts_to_grade(test_result)
print(f'You scored {test_result} points on the test. Your final grade is {final_grade}')
''',

    "uni4-4-6.py": '''def day_name(day_number):
    days = {
        1: 'Monday', 2: 'Tuesday', 3: 'Wednesday',
        4: 'Thursday', 5: 'Friday', 6: 'Saturday', 7: 'Sunday'
    }
    return days.get(day_number, '')

print('The name of day 5 in the week is', day_name(5))
print('The name of day 3 in the week is', day_name(3))
print('The name of day 7 in the week is', day_name(7))
''',

    "icao.py": '''def icao(letter):
    alphabet = {
        'A': 'Alfa', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta',
        'E': 'Echo', 'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel',
        'I': 'India', 'J': 'Juliett', 'K': 'Kilo', 'L': 'Lima',
        'M': 'Mike', 'N': 'November', 'O': 'Oscar', 'P': 'Papa',
        'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
        'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray',
        'Y': 'Yankee', 'Z': 'Zulu'
    }
    return alphabet.get(letter.upper(), letter)

name = input('Enter name: ')
spelled = [icao(char) for char in name if char.isalpha()]
print('Spelled name:', ' '.join(spelled))
''',

    "uni4-4-8.py": '''def time_string(hours, minutes, time_format):
    if time_format == '24':
        return f'{hours:02d}:{minutes:02d}'
    elif time_format == '12':
        suffix = 'am' if hours < 12 else 'pm'
        display_hour = hours % 12
        if display_hour == 0:
            display_hour = 12
        return f'{display_hour}:{minutes:02d}{suffix}'

print(time_string(15, 38, '24'))
print(time_string(8, 3, '24'))
print(time_string(0, 5, '24'))
print(time_string(11, 15, '12'))
print(time_string(0, 7, '12'))
print(time_string(7, 30, '12'))
print(time_string(12, 46, '12'))
print(time_string(13, 10, '12'))
print(time_string(19, 2, '12'))
''',

    "converters.py": '''def m_to_cm(n):
    return n * 100

def cm_to_m(n):
    return n / 100

def cm_to_inch(n):
    return n / 2.54

def feet_inch_to_cm(feet, inches):
    return (feet * 12 + inches) * 2.54
''',

    "test_converters.py": '''import converters

print('Three meters is', converters.m_to_cm(3), 'cm')
print('100 cm is', round(converters.cm_to_inch(100), 2), 'inches')
print('5 feet 10 inches is', converters.feet_inch_to_cm(5, 10), 'cm')
''',

    "keyboard.py": '''def input_string(message):
    return str(input(message))

def input_integer(message):
    return int(input(message))

def input_real(message):
    return float(input(message))

def input_boolean(message):
    return input(message).strip().lower() == 'y'
''',

    "uni4-5-3.py": '''import keyboard

first_name = keyboard.input_string('Enter name: ')
last_name = keyboard.input_string('Enter last name: ')
age = keyboard.input_integer('Enter age: ')
salary = keyboard.input_real('Enter salary: ')
is_salary_hidden = keyboard.input_boolean('Hide salary? (y/n): ')

print('DATA RECORD')
print('===========')
print('Name:', first_name, last_name)
print('Age:', age)
if not is_salary_hidden:
    print('Salary:', salary)
''',

    "figures.py": '''def draw_square(pen, length):
    for _ in range(4):
        pen.forward(length)
        pen.right(90)

def draw_triangle(pen, length):
    for _ in range(3):
        pen.forward(length)
        pen.left(120)

def draw_rectangle(pen, length_a, length_b):
    for _ in range(2):
        pen.forward(length_a)
        pen.right(90)
        pen.forward(length_b)
        pen.right(90)
''',

    "draw_figures.py": '''import figures
import turtle

window = turtle.Screen()
window.bgcolor("lightgreen")

pen = turtle.Turtle()
pen.speed(5)

def move_to(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

move_to(-200, 150)
figures.draw_square(pen, 60)
move_to(100, 150)
figures.draw_square(pen, 80)

move_to(-200, 0)
figures.draw_triangle(pen, 70)
move_to(100, 0)
figures.draw_triangle(pen, 90)

move_to(-200, -100)
figures.draw_rectangle(pen, 100, 50)
move_to(100, -100)
figures.draw_rectangle(pen, 120, 60)

pen.hideturtle()
window.mainloop()
''',

    "months.py": '''def month(n):
    names = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    return names[n - 1] if 1 <= n <= 12 else "Invalid month"
''',

    "uni4-7-3.py": '''import months

n = int(input("Enter month number: "))
print(f"The name of month {n} is {months.month(n)}")
''',

    "letter_counter.py": '''def count_letter(text, letter):
    return text.count(letter)
''',

    "uni4-7-4.py": '''import letter_counter

text = "You never get a second chance to make a first impression"
print(text)
print(f"The number of letter 'e': {letter_counter.count_letter(text, 'e')}")
''',

    "range_check.py": '''def in_range(n, x, y):
    return x <= n <= y
''',

    "uni4-7-5.py": '''import range_check

num = int(input("A number: "))
res = "yes" if range_check.in_range(num, 2, 15) else "no"
print(f"Number {num} in the range <2,15>: {res}")
''',

    "card_mask.py": '''def hide(card_number):
    return card_number[:2] + "*" * 10 + card_number[-4:]
''',

    "uni4-7-6.py": '''import card_mask

card = "5290312400019022"
print(card_mask.hide(card))
''',

    "uni4-7-7.py": '''def f(binary_number):
    return bool(binary_number) and all(ch in ('0', '1') for ch in binary_number)

print(f("101101"))
print(f("1311a10100"))
''',

    "uni4-7-8.py": '''def f(amount_to_pay):
    coins = 0
    for coin in (5, 2, 1):
        coins += amount_to_pay // coin
        amount_to_pay %= coin
    return coins

print(f(23))
print(f(8))
print(f(2))
print(f(0))
''',

    "uni4-7-9.py": '''def f(number, even):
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
''',

    "uni4-7-10.py": '''def f(x, y):
    return sum(1 for n in range(x, y + 1) if n < 0 and n % 2 == 0)

print(f(-7, 8))
print(f(-1, 11))
''',

    "uni4-7-11.py": '''def f(n1, n2, n3):
    return n1 < 0 or n2 < 0 or n3 < 0

print(f(11, 6, -4))
print(f(5, 4, 14))
''',

    "uni4-7-12.py": '''def f(n):
    return "/".join(["*"] * n)

print(f(4))
print(f(1))
''',

    "uni4-7-13.py": '''def f(n):
    return "".join(str(i) for i in range(1, n + 1))

print(f(11))
print(f(4))
''',

    "uni4-7-14.py": '''def f(number1, number2, operator):
    ops = {
        '+': number1 + number2,
        '-': number1 - number2,
        '*': number1 * number2,
        '%': number1 % number2,
        '**': number1 ** number2
    }
    return ops.get(operator)

print(f(2, 3, "+"))
print(f(2, 3, "%"))
print(f(2, 3, "**"))
print(f(2, 3, "*"))
print(f(2, 3, "-"))
''',

    "uni4-7-15.py": '''def f(detector):
    count = 0
    for event in detector:
        if event == '+':
            count += 1
            if count >= 3:
                return True
        elif event == '-':
            count -= 1
    return False

print(f("+-+++-+---"))
print(f("+-+-+-+-"))
print(f("+-++-+--"))
print(f("+-++-++-+---"))
''',

    "uni4-7-16.py": '''def f(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    a, b = 0, 1
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b

print(f(5))
print(f(9))
''',

    "uni4-7-17.py": '''def f(palindrome):
    return palindrome == palindrome[::-1]

print(f("radar"))
print(f("12-11-21"))
print(f("book"))
''',

    "uni4-7-18.py": '''def f(sentence):
    return sentence.replace(" ", "")

print(f("integrated development environment"))
print(f("A programming language is a system of notation for writing computer programs"))
''',

    "uni4-7-19.py": '''def f(number):
    s = str(abs(number))
    return sum(int(d) for d in s if s.count(d) > 1)

print(f(1027))
print(f(230335))
print(f(513553007))
''',

    "uni4-7-20.py": '''def f(n):
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if all(candidate % i != 0 for i in range(2, int(candidate ** 0.5) + 1)):
            count += 1
    return candidate

print(f(1))
print(f(5))
''',

    "uni4-7-21.py": '''def f(number1, number2, number3):
    return max(number1, number2, number3) - min(number1, number2, number3)

print(f(7, 4, 9))
print(f(2, 12, 8))
''',

    "uni4-7-22.py": '''def f(name):
    return "".join(word[0] for word in name.split())

print(f("Internet of Things"))
print(f("For Your Information"))
print(f("Python"))
''',

    "uni4-7-23.py": '''def f(password):
    return len(password) >= 6 and len(set(password)) == len(password)

print(f("ax15"))
print(f("book123"))
print(f("A2water3"))
print(f("qwerty"))
print(f(""))
''',

    "uni4-7-24.py": '''def f(expression):
    total = int(expression[0])
    for i in range(1, len(expression), 2):
        op, num = expression[i], int(expression[i + 1])
        total = total + num if op == '+' else total - num
    return total

print(f("2+3"))
print(f("3+8+1"))
print(f("2+3-4+5-0"))
''',

    "uni4-7-25.py": '''def f(x, y):
    return sum(n for n in range(x, y + 1) if n % 6 == 0 and n % 4 != 0)

print(f(1, 20))
print(f(10, 30))
''',

    "uni4-7-26.py": '''def f(text):
    return "-".join(text)

print(f("University"))
print(f("UE"))
print(f("x"))
print(f(""))
''',

    "uni4-7-27.py": '''def f(product_code):
    digits = [int(d) for d in product_code[:3]]
    return sum(digits) % 7 == int(product_code[3])

print(f("1082"))
print(f("2035"))
print(f("1114"))
print(f("7071"))
''',

    "uni4-7-28.py": '''def f(dice):
    max_streak = 0
    best_digit = None
    current_streak = 0
    prev_digit = None

    for d in dice:
        if d == prev_digit:
            current_streak += 1
        else:
            prev_digit = d
            current_streak = 1

        if current_streak > max_streak:
            max_streak = current_streak
            best_digit = int(d)

    return best_digit

print(f("5233165554211"))
print(f("2133"))
''',

    "uni4-7-29.py": '''def factorial(n):
    if n == 0 or n == 1:
        return 1
    if n > 1:
        return n * factorial(n - 1)

print("5! =", factorial(5))
''',

    "uni4-7-30.py": '''def sum_natural(n):
    if n <= 1:
        return n
    return n + sum_natural(n - 1)

print("Sum of natural numbers <1,10>:", sum_natural(10))
''',

    "uni4-7-31.py": '''def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

print("5^3 =", power(5, 3))
'''
}

for filename, content in files.items():
    path = os.path.join(FOLDER, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print(f"Created {len(files)} files inside {FOLDER}/")

# Stage, commit, and push to GitHub
subprocess.run(["git", "add", FOLDER], check=True)
subprocess.run(["git", "commit", "-m", "Add all 04-Functions exercises"], check=True)
subprocess.run(["git", "push"], check=True)
print("Successfully committed and pushed to GitHub!")