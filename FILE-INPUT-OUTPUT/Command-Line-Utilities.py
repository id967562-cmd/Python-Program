print("=====PYTHON CALCULATOR=====")

name = input("Enter your name: ")
print("Welcome",name)

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Choose and operator: ")

a=float(input("Enter first number:"))
b=float(input("Enter second number:"))

if choice == "1":
    print("Result:",a+b)
elif choice == "2":
    print("Result:",a-b)
elif choice == "3":
    print("Result:",a/b)
elif choice =="4":
    if b!=0:
        print("Result:",a/b)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid choice")



import argparse
parser = argparse.ArgumentParser()
parser.add_argument("num1",type=int)
parser.add_argument("num2",type=int)

args = parser.parse_args()
result= args.num1 + args.num2
print("Result:",result)





