import math

def calculate_area_rectangle(length, width):
    """Calculate the area of a rectangle."""
    return length * width

def calculate_area_circle(radius):
    """Calculate the area of a circle."""
    return math.pi * math.pow(radius, 2)

def calculate_area_triangle(base, height):
    """Calculate the area of a triangle."""
    return 0.5 * base * height