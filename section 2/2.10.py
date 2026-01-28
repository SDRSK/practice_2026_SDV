class Car:
    def __init__(self, brand, year, mileage):
        self.brand = brand
        self.year = year
        self._mileage = mileage  

    @property
    def mileage(self):
        return self._mileage

    @mileage.setter
    def mileage(self, value):
        if value >= 0:
            self._mileage = value
        else:
            print("Пробіг не може бути від’ємним!")

car = Car("BMW", 2020, 15000)
print(car.mileage)
car.mileage = -100  
car.mileage = 20000
print(car.mileage)
