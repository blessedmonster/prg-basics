time_24 = input('Enter time (24-hour format): ')
hours_str, minutes_str = time_24.split(':')
hours = int(hours_str)

suffix = 'am' if hours < 12 else 'pm'
display_hour = hours % 12
if display_hour == 0:
    display_hour = 12

print(f'Time in 12-hour format: {display_hour}:{minutes_str}{suffix}')
