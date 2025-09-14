class Visual_pet:
  def __init__(self, name, colour, legs):
    self.name = name
    self.colour = colour
    self.legs = legs

  def real_name(self):
    print(self.name)
  def real_colour(self):
    print(self.colour)

result = Visual_pet("Jerry", "Brown", "2")
result.real_name()
result.real_colour()
print(result.legs)
