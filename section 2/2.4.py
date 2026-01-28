class Car:
    def __init__(self, brand, year, mileage):
        self.brand = brand
        self.year = year
        self.mileage = mileage

    def drive(self, km):
        self.mileage += km

    def info(self):
        return f"{self.brand}, {self.year}, пробіг: {self.mileage} км"

    def __str__(self):
        return self.info()

car = Car("BMW", 2020, 15000)
print(car)
car.drive(200)
print("Після поїздки:", car)
print("Програма для збереження інформації про автомобіль.")