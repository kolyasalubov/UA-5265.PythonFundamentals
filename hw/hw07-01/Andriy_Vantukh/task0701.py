#First One

def largest_number(n1,n2):
    """
    Function to return the largest of two numbers.
    """
    if n1 > n2:
        return n1
    else:
        return n2

# print(largest_number.__doc__)
# print(largest_number(5, 10))


#Second One
import math

def triangle_area(base, height):
    """
    Function to calculate the area of a triangle.
    """
    return 0.5 * base * height

def rectangle_area(length, width):
    """
    Function to calculate the area of a rectangle.
    """
    return length * width

def circle_area(radius):
    """
    Function to calculate the area of a circle.
    """
    return math.pi * math.pow(radius, 2)

# choice = input("Choose a shape to calculate its area: (1 - triangle, 2 - rectangle, 3 - circle) ")

# if choice == "1":
#     base = float(input("Enter the base of the triangle: "))
#     height = float(input("Enter the height of the triangle: "))
#     print("The area of the triangle is:", triangle_area(base, height))
# elif choice == "2":
#     length = float(input("Enter the length of the rectangle: "))
#     width = float(input("Enter the width of the rectangle: "))
#     print("The area of the rectangle is:", rectangle_area(length, width))
# elif choice == "3":
#     radius = float(input("Enter the radius of the circle: "))
#     print("The area of the circle is:", circle_area(radius))
# else:
#     print("Invalid choice.")


# Third One


def count_characters(text):
    result = {}
    for char in text:
        if char in result:
            result[char] += 1
        else:
            result[char] = 1
    return result

# print(count_characters("hello"))