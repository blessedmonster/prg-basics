def f(detector):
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
