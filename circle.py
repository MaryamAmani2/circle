
def circle_area(radius):
    return 3.14 * radius * radius 

radius = float(input("Please enter the radius:"))
area = circle_area(radius)
print("circle_area:",area)


def circle_circumference(radius):
    return 2 * 3.14 * radius

radius = float(input("Please enter radius:"))
circumference = circle_circumference(radius) 
print("circle_circumference:",circumference)