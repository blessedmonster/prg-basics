class Phone():
    def __init__(self,brand,battery,camera):
        self.brand = brand
        self.battery = battery
        self.camera = camera
        self.locked = True
        self.charged = 100
        self.connectedvpn = True

    def unlocked(self):
        self.locked = False
    def use_battery(self, amount):
        self.charged = self.charged - amount
    def display_info(self):
        print(f"phone brand is {self.brand}")
        print(f"batter is {self.battery}")
        print(f"camera is {self.camera}")
        print(f"batter has {self.charged}%")
    def togglevpn(self):
        self.connectedvpn = not self.connectedvpn
        if self.connectedvpn:
            print("Mullvad is conected")
        else:
            print("Doxxed lil bro")
    

def main():
    myphone = Phone("iphone","7000Mah","48Mp")
    myphone.use_battery(35)
    myphone.unlocked()
    myphone.togglevpn()
    myphone.display_info()
if __name__=="__main__":
    main()


