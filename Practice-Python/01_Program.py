# Printing Hello Python
print("Hello Python!")

#Write a Python program to do arithmetical operations addition and division.
a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))

sum = a + b
print(f"Sum of a and b is {sum}")
if b==0:
    print("Error : Division by zero is not allowed.")
else: 
    division = a / b
    print(f"Division of a and b is {division}")

# Write a Python program to find the area of a triangle.
base = float(input("Enter the value of b: "))
height = float(input("Enter the value of h: "))

AreaOfTriangle = 0.5*base*height
print(f"Area of triangle is {AreaOfTriangle}")

# Write a Python program to swap two variables.
x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))

print(f"Original value of x={x} and y={y}")
temp = x
x=y
y=temp

print(f"After swapping the number x={x} and y={y}")

