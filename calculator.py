#for addition
def add(a, b):
    return a + b

#for substraction
def subtract(a, b):
    return a - b

#for multiplication
def multiply(a, b):
    return a * b

#for division 
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

#for modulo
def modulo(a,b):
    if b==0:
        return "Cannot divide by zero"
    return a%b

print("Simple Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Modulo")
print("6. Exit")
while True:
    choice = int(input("Choose any number : "))
    if choice !=6:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    if choice == 1:
        print("Result:", add(num1, num2))
    elif choice == 2:
        print("Result:", subtract(num1, num2))
    elif choice == 3:
        print("Result:", multiply(num1, num2))
    elif choice == 4:
        print("Result:", divide(num1, num2))
    elif choice == 5:
        print("Result:",modulo(num1,num2))
    elif choice== 6:
        break
    else:
        print("Invalid choice")
