# tv_show.py file
# main program
import tv

def main():
   # object creation
   TVset = tv.TV()

   # --- Task 4: Channel list setup ---
   print("--- Task 4 ---")
   TVset.show_status()
   TVset.turn_on()
   TVset.show_status()
   TVset.show_channels()
   TVset.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])
   TVset.show_channels()
   TVset.show_status()
   TVset.turn_off()

   # --- Task 5: 7+ channels and changing channels ---
   print("\n--- Task 5 ---")
   TVset.turn_on()
   TVset.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "National Geographic"])
   
   for ch in [1, 4, 7, 10]:  # 10 exceeds the list, so no name is displayed
      TVset.set_channel(ch)
      TVset.show_status()

   # --- Task 6: Volume control (0 to 10) ---
   print("\n--- Task 6 ---")
   TVset.set_channel(4)
   TVset.show_status()

   TVset.volume_down()  # stays at 0
   TVset.show_status()

   for _ in range(12):  # caps at 10
      TVset.volume_up()
   TVset.show_status()

   TVset.volume_down()
   TVset.volume_down()
   TVset.show_status()

   TVset.turn_off()
   TVset.show_status()

if __name__ == "__main__":
   main()
