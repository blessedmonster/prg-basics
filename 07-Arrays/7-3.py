<<<<<<< HEAD
###
# Returns the name of the day of the week for a given day number (1-Monday ... 7-Sunday)
#
def weekday(n):
      weekdays = ["Monday", "Tuesday", "Wednesday",
         "Thursday", "Friday", "Saturday", "Sunday"]
      return weekdays[n-1]

if __name__ == "__main__":
      print(weekday(1))
      print(weekday(4))
      print(weekday(7))
      
=======
def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday","Thursday", "Friday", "Saturday", "Sunday"]
    if n == 1:
        return 1-Monday
    elif n == 4:
        return 4-Thursday
    elif n == 7:
        return 7-Sunday

weekday(7)
>>>>>>> 8a90b4e6ecdba9cf3c20dc2484d2106a49d122fb
