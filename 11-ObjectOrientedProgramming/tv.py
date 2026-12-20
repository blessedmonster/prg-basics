# tv.py file
# class definition
class TV:
   def __init__(self):
      self.is_on = False
   def turn_off(self):
      self.turn_on = False
   def turn_on (self):
      self.turn_on = True
   def show_status(self):
      print(f"{self.turn_on}")
