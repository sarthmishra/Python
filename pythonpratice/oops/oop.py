class car:
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.make}{self.model}{self.year}")


class ElectricCar(car):
    def __init__(self,make,model,year,Battery_Life):
        super().__init__(make,model,year)
        self.Battery_Life = Battery_Life

    def display_info(self):
        super().display_info()
        print(f"Battery Capacy : {self.Battery_Life} kwh")



Electric_Car = ElectricCar("toyota","Camry","2000","5000")
Electric_Car.display_info()

car1 = car("Toyota"," camry"," 2022")
car2 = car("Ford"," Mustang"," 2022")

#car1.display_info()
#car2.display_info()