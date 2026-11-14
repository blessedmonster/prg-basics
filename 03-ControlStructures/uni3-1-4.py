account_balance = 500
total_payment = float(input('Enter total payment: '))

if total_payment <= account_balance:
    print('Payment completed')
else:
    print('No funds')
