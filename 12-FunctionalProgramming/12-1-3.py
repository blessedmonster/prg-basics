def ms_to_kmh(ms):
    n = ms
    return ms * 3600 / 1000

n = int(input("Input your speed to convert: "))

speed = ms_to_kmh(n)
print(f"Your speed in m/s is {n} and your speed in km/h is {speed}")

