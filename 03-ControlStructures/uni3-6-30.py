for row in range(1, 8):
    nums = [str(row + col * 7) for col in range(7)]
    print(' '.join(nums))
