def f(dice):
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
