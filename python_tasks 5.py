# === Завдання 1: Animal ===

class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound(self):
        print(f"{self.name} видає звук: *{self.species} sound*")


animal1 = Animal("Рекс", "Собака", 5)
animal2 = Animal("Мурчик", "Кіт", 3)

animal1.make_sound()
animal2.make_sound()


# === Завдання 2: Rectangle ===

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


rect1 = Rectangle(5, 10)
rect2 = Rectangle(3, 7)

print("Площа першого прямокутника:", rect1.calculate_area())
print("Площа другого прямокутника:", rect2.calculate_area())


# === Завдання 3–4: Vehicle, наслідування, поліморфізм ===

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Це {self.make} {self.model} {self.year} року виробництва.")


class Car(Vehicle):
    def __init__(self, make, model, year, fuel_type):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type

    def start_engine(self):
        print("Двигун автомобіля заведено.")

    def display_info(self):
        print(f"Авто: {self.make} {self.model}, {self.year} р., паливо: {self.fuel_type}")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_volume):
        super().__init__(make, model, year)
        self.engine_volume = engine_volume

    def display_info(self):
        print(f"Мотоцикл: {self.make} {self.model}, {self.year} р., об’єм двигуна: {self.engine_volume} см³")


class Bicycle(Vehicle):
    def __init__(self, make, model, year, bicycle_type):
        super().__init__(make, model, year)
        self.bicycle_type = bicycle_type

    def display_info(self):
        print(f"Велосипед: {self.make} {self.model}, {self.year} р., тип: {self.bicycle_type}")


car = Car("Toyota", "Camry", 2020, "бензин")
motorcycle = Motorcycle("Yamaha", "R1", 2018, 1000)
bicycle = Bicycle("Cannondale", "Trail 7", 2022, "гірський")

vehicles = [car, motorcycle, bicycle]

for v in vehicles:
    v.display_info()

