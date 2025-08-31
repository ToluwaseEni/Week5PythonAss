class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = 100
    
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"
    
    def make_call(self, contact):
        print(f"📞 Calling {contact} from {self.model}...")
    
    def use_battery(self, amount):
        self.battery -= amount
        if self.battery <= 0:
            self.battery = 0
            print(f"{self.model} battery is dead! 🔋")
        else:
            print(f"{self.model} battery at {self.battery}%")

class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system
    
    def play_game(self, game):
        print(f"🎮 Playing {game} on {self.model} with {self.cooling_system} cooling system!")
        self.use_battery(20)


# Example run
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", 256)
    phone2 = GamingPhone("Asus", "ROG Phone 7", 512, "Liquid Cooling")

    print(phone1.phone_info())
    phone1.make_call("Mom")
    phone1.use_battery(30)

    print("\n" + phone2.phone_info())
    phone2.play_game("Call of Duty Mobile")
