# Parent class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

    def start(self):
        return "Vehicle is starting..."

# Child class (inherits from Vehicle)
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        # call parent __init__
        super().__init__(brand, model)
        self.fuel_type = fuel_type

    # override parent method
    def start(self):
        base_msg = super().start()      # call parent version
        return f"{base_msg} Car is ready to drive on {self.fuel_type}."

    def car_details(self):
        return f"{self.info()} | Fuel: {self.fuel_type}"

# Using the classes
my_car = Car("Toyota", "Camry", "Petrol")

print(my_car.car_details())   # uses method from parent + child
print(my_car.start())         # overridden method in Car
