class Car:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(self.brand, "ishga tushdi")

class ElectricCar(Car):
    def __init__(self, brand, battery):
        super().__init__(brand)
        self.battery = battery

    def battery_info(self):
        print("Batareya:", self.battery)

tesla = ElectricCar("Tesla", 90)

tesla.start()
tesla.battery_info()

bmw = ElectricCar("BMW", 70)

bmw.start()
bmw.battery_info()
