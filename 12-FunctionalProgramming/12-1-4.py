n1 = int(input("Put first number here: "))

ms_speed_km = lambda ms: ms * 3600 / 1000

result = ms_speed_km(n1)
print(f"Your speed in m/s is {n1} and your speed in km/h is {result}")