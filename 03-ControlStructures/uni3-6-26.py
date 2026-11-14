correct_pin = '0805'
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
