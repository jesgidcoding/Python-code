class animals:
  def __init__(self, lives, legs, colour):
    self.lives = lives
    self.legs = legs
    self.colour = colour

class Higher(animals):
  def __init__(self, lives, legs, colour, name):
    super(). __init__(lives, legs, colour)
    self.name = name

type = Higher(9, 4, "Brown", "Puss in boot")
print(type.lives, type.legs, type.colour, type.name)
