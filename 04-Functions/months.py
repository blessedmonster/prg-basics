def month(n):
    names = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    return names[n - 1] if 1 <= n <= 12 else "Invalid month"
