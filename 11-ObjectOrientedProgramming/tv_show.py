# tv_show.py file
# main program
import tv

def main():
   # object creation
   TVset = tv.TV()

   # object usage
   TVset.show_status()
   TVset.turn_on()
   TVset.show_status()

if __name__ == "__main__":
   main() 
