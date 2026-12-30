import math

# завдання 1
def largest_number(a, b):
    """Повертає більше число з двох"""
    return max(a, b)

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(largest_number(a, b))


# завдання 2
def rectangle_area(a, b):
    return a * b

def triangle_area(a, h):
    return a * h / 2

def circle_area(r):
    return math.pi * r ** 2

print("1. Rectangle")
print("2. Triangle")
print("3. Circle")

choice = input("Choose a figure: ")

if choice == "1":
    a = float(input("Enter length: "))
    b = float(input("Enter width: "))
    print(rectangle_area(a, b))

elif choice == "2":
    a = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print(triangle_area(a, h))

elif choice == "3":
    r = float(input("Enter radius: "))
    print(circle_area(r))

else:
    print("Invalid choice")


# завдання 3
def count_characters(text):
    result = {}

    for char in text:
        if char in result:
            result[char] += 1
        else:
            result[char] = 1

    return result

text = input("Enter a string: ")
print(count_characters(text))