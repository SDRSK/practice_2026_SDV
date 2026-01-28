import math

def rectangle_area(width, height):
    return width * height

def circle_area(radius):
    return math.pi * radius ** 2

print("Процедурний підхід:")
print("Площа прямокутника 5x3:", rectangle_area(5, 3))
print("Площа кола радіусом 4:", circle_area(4))
