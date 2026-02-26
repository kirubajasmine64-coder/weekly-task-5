class Vehicle:
    def __init__(self, brand, speed, fuel_type):
        self.brand = brand
        self.speed = speed
        self.fuel_type = fuel_type
    def display_info(self):
        print("Brand:", self.brand)
        print("Speed:", self.speed, "km/h")
        print("Fuel Type:", self.fuel_type)
class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type, number_of_doors):
        super().__init__(brand, speed, fuel_type)
        self.number_of_doors = number_of_doors
    def display_info(self):
        super().display_info()
        print("Number of Doors:", self.number_of_doors)
class Bike(Vehicle):
    def __init__(self, brand, speed, fuel_type, helmet_required):
        super().__init__(brand, speed, fuel_type)
        self.helmet_required = helmet_required
    def display_info(self):
        super().display_info()
        print("Helmet Required:", self.helmet_required) 
class Bus(Vehicle):
    def __init__(self, brand, speed, fuel_type, seating_capacity):
        super().__init__(brand, speed, fuel_type)
        self.seating_capacity = seating_capacity
    def display_info(self):
        super().display_info()
        print("Seating Capacity:", self.seating_capacity) 
car1 = Car("Toyota", 120, "Petrol", 4)
bike1 = Bike("Yamaha", 100, "Petrol", True)
bus1 = Bus("Volvo", 80, "Diesel", 50)

car1.display_info()
bike1.display_info()
bus1.display_info()