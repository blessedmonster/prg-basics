distance = int(input("Input your distance: "))
hours = int(input("Input your hours of travel: "))
minutes = int(input("Input minutes of travel: "))

avg_speed = lambda distance,hours,minutes: distance / (hours +(minutes/ 60)) 

result = avg_speed(distance,hours,minutes)

print(f"your distance is {distance} and your time is {hours} hours and  {minutes} minutes and your average speed is {result}")