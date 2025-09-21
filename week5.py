# Parent class (Device)
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def info(self):
        return f"{self.brand} {self.model}"


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Call parent constructor
        self.os = os
        self.__storage = storage  # Encapsulation: private variable

    def get_storage(self):
        return self.__storage

    def set_storage(self, new_storage):
        if new_storage > 0:
            self.__storage = new_storage
        else:
            print("❌ Storage must be positive")

    # Methods
    def call(self, number):
        print(f"📞 Calling {number} using {self.brand} {self.model}...")

    def install_app(self, app_name):
        print(f"📲 Installing {app_name} on {self.model}...")
    def info(self):
        return f"{self.brand} {self.model} runs {self.os} with {self.__storage}GB storage"
class Car:
    def move(self):
        print("🚗 Driving on the road")

class Plane:
    def move(self):
        print("✈️ Flying in the sky")

class Boat:
    def move(self):
        print("⛵ Sailing on the water")
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
print(phone1.info())

phone1.call("123-456-789")
phone1.install_app("WhatsApp")

print("Storage before:", phone1.get_storage())
phone1.set_storage(512) 
print("Storage after:", phone1.get_storage())
print(phone1.info())

print("\n--- Polymorphism with vehicles ---")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
