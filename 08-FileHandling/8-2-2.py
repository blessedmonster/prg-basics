###
# Writes Seven Wonders of the World to a file
#
seven_wonders = [
   "Great Wall of China",
   "Petra",
   "Christ the Redeemer",
   "Machu Picchu",
   "Chichen Itza",
   "Roman Colosseum",
   "Taj Mahal"
]

# Name of the file to write to
file_name = 'seven_wonders.txt'

# Sort data alphabetically
file_data = sorted(seven_wonders)

# Write data to the file
with open(file_name, 'w') as file:
      for item in file_data:
            file.write(f"{item}\n")

with open(file_name, 'r') as file:
    print(file.read())
