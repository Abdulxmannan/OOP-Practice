class Car:

    def __init__(self, make_and_model, year, gearbox):
        self.make_and_model = make_and_model
        self.year = year
        self.gearbox = gearbox
    
    def drive(self):
        print(f"{self.make_and_model} {self.year}{self.gearbox} is now driving")
    def drive(self):
        print(f"{self.make_and_model} {self.year}{self.gearbox} is Stopped!")
    

mycar = Car("BMW 325i", '2002', 'Automatic')

print(f"my car's make and model is{mycar.make_and_model}")
print(f"my car's year of production is{mycar.year}")
print(f"my car's gearbox is{mycar.gearbox}")