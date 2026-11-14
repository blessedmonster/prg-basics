import time

countdown = int(input("Enter number of seconds: "))
words = {5: "five", 4: "four", 3: "three", 2: "two", 1: "one"}

while countdown > 0:
    print(words.get(countdown, countdown))
    time.sleep(1)
    countdown -= 1

print("Time's up!")
