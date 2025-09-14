class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

class Police(Person):
  def __init__(self, name, age, colour):
    super(). __init__(name, age)
    self.colour = colour

type = Police("Gideon", 15, "Red")
print(type.colour, type.name, type.age)

