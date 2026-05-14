class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

    def calculate_area(self):
        return self.length * self.width

# External code for testing
rect1 = Rectangle(10, 5)
rect2 = Rectangle(7, 3)

print(f"Rectangle 1: Perimeter = {rect1.calculate_perimeter()}, Area = {rect1.calculate_area()}")
print(f"Rectangle 2: Perimeter = {rect2.calculate_perimeter()}, Area = {rect2.calculate_area()}")