#Regular Super Ball
class Ball:
    def __init__(self, ball_type = "regular"):
        self.ball_type = ball_type
    
b1 = Ball()
b2 = Ball("Football")

print(b1.ball_type)
print(b2.ball_type)


#Color Ghost
import random
class Ghost:
    def __init__(self):
        self.color = random.choice(['white', 'yellow', 'purple','red'])

ghost1 = Ghost()
ghost2 = Ghost()

print(ghost1.color)
print(ghost2.color)

#Basic subclasses - Adam and Eve
class Human:
    pass

class Man(Human):
    pass

class Woman(Human):
    pass

def God():
    return [Man(), Woman()]


#Classy Classes
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    
    @property
    def info(self):
        return f"{self.name}s age is {self.age}"


#Build Spheres
from math import pi, pow

class Sphere:
    def __init__(self, radius:float, mass: float):
        self.radius = radius
        self.mass = mass

    def get_radius(self):
        return self.radius

    def get_mass(self):
        return self.mass

    def get_volume(self):
        return round((4 / 3) * pi * pow(self.radius, 3), 5)

    def get_surface_area(self):
        return round(4 * pi * pow(self.radius, 2), 5)

    def get_density(self):
        return round(self.get_mass() / self.get_volume(), 5)

ball = Sphere(2,50)
print(ball.get_radius())
print(ball.get_mass())
print(ball.get_volume())
print(ball.get_surface_area())
print(ball.get_density())


#Python's Dynamic Classes #1
def class_name_changer(cls, new_name):
    if new_name.isalnum() and new_name[0].isupper():
        cls.__name__ = new_name
    else:
        raise ValueError("Invalid class name")


