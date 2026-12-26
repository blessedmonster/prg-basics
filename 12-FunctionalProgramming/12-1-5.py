def avg_speed(distance,hours,minutes):
    return distance / (hours +(minutes/ 60)) 

distance = int(input("Input your distance: "))
hours = int(input("Input your hours of travel: "))
minutes = int(input("Input minutes of travel: "))

result = avg_speed(distance,hours,minutes)

print(f"your distance is {distance} and your time is {hours} hours and  {minutes} minutes and your average speed is {result}")