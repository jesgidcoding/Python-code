
class Car:      #Car object

    no_of_wheels = 4            #Class variables[Blueprints]
    no_of_cars = 0

    def __init__(self, model, color, for_sale, year):
    #Constructor( __init__(self, ) ), stuffs like model, color, for_sale and year are called "Attribute"
        self.model = model
        self.color = color      #Instance variables, the term self.color[Attribute] is used to assign the attribute
        self.year = year
        self.for_sale = for_sale
        Car.no_of_cars += 1         #this iterates the number of Car objects going to the constructor

    # Methods[They define what the object can do.]
    def drive(self):
        print(f"You drive a {self.year} {self.color} {self.model} car")

    # Methods
    def stop(self):
        print("You stopped a {} {} {} car".format(self.year, self.color, self.model))


car1 = Car("Toyota", "Blue", True, 2023)
car2 = Car("Lamborghini", "Green", False, 2024)     #They are called Objects/Instances of class Car
car3 = Car("Mclaren", "orange", True, 2022)

car1.drive()
car2.stop()             #To access the Methods
car3.drive()

print(car1.model)       #To access each attribute of Car
print(car2.year)

print(f"\nThe cars have {Car.no_of_wheels} wheels")
print(f"There are {Car.no_of_cars} cars")               #accessing from a class variable by the class name itself
print("There are {} cars and each of them has {} wheels".format(Car.no_of_cars, Car.no_of_wheels))
print(car1.model)
print(car2.model)       #To also access each attributes of Car
print(car3.model)




# Car.drive(car2)
# Car.stop(car1)

# print("")
# print(car1.model)
# print(car1.year)
# print(car1.color)
# print(car1.for_sale)
# print("")
# print(car2.model)
# print(car2.year)
# print(car2.color)
# print(car2.for_sale)

