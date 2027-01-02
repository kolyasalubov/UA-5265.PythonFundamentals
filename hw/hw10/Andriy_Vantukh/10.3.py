#Task 1
class Polygon:
    def __init__(self, sides: int):
        self.sides = sides

    def area(self):
        return "Area"

class Rectangle(Polygon):
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.height * self.width


myrect = Rectangle(4,2)
print(myrect.area())


#Task 2
class Human:

    species = "Homosapiens"

    def __init__(self,name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}"

    @classmethod
    def get_species(self):
        return self.species

    @staticmethod
    def generic_message():
        return "hey"



person1 = Human("Andrew")
person2 = Human("Adelle")
print(person1.greet())
print(person2.greet())

print(Human.get_species())
print(Human.generic_message())

#Task 3
class Employee:

    count = 0

    def __init__(self, name: str, salary: int):
        self.name = name
        self.salary = salary
        Employee.count += 1


    @classmethod
    def total_employees(self):
        return f"Total employees: {self.count}"

    def display_info(self):
        print(f"Name: {self.name}, Salary: {self.salary}")


e1 = Employee("Person1", 3000)
e2 = Employee("Person2", 4000)

print(Employee.total_employees())
e1.display_info()
e2.display_info()

print("Base:", Employee.__base__)
print("\nNamespace:", Employee.__dict__)
print("\nName:", Employee.__name__)
print("\nModule:", Employee.__module__)
print("\nDoc:", Employee.__doc__)