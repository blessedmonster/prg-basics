# Read temperature in Celsius from the keyboard
celsius = float(input('Enter temperature in Celsius: '))

# Convert Celsius to Kelvin and Fahrenheit
kelvin = celsius + 273.15
fahrenheit = (celsius * 9 / 5) + 32

# Print results
print(f'Kelvin: {kelvin:.2f} K')
print(f'Fahrenheit: {fahrenheit:.2f} F')
