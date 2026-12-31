import formulas as f


if __name__ == "__main__":
    choice = input("Choose a shape (1-rectangle, 2-circle, 3-triangle): ").strip().lower()

    if choice == "1" or choice == "rectangle":
        length = float(input("Enter the length of the rectangle: "))
        width = float(input("Enter the width of the rectangle: "))
        area = f.calculate_area_rectangle(length, width)
        print(f"The area of the rectangle is: {area}")
    elif choice == "2" or choice == "circle":
        radius = float(input("Enter the radius of the circle: "))
        area = f.calculate_area_circle(radius)
        print(f"The area of the circle is: {area}")
    elif choice == "3" or choice == "triangle":
        base = float(input("Enter the base of the triangle: "))
        height = float(input("Enter the height of the triangle: "))
        area = f.calculate_area_triangle(base, height)
        print(f"The area of the triangle is: {area}")
    else:
        print("Invalid choice. Please select a valid shape.")
