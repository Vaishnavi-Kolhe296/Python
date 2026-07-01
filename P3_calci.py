def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        return "cant divide by zero"
    else:
        return a/b
    
while True:
    print("\n------Calculator-------")
    print("1.Add")
    print("2.subtract")
    print("3.multiply")
    print("4.divide")
    print("5.exit")
    
    choice = int(input("Enter your choice = "))
    
    if choice == 5:
        print("Thankyou for using calculator")
        break

    num1 = float(input("Enter no 1: "))
    num2 = float(input("Enter no 2: "))
    
    if choice == 1:
        print("Result =", add(num1, num2))
    elif choice == 2:
        print("Result =", subtract(num1, num2))
    elif choice == 3:
        print("Result =", multiply(num1, num2))
    else:
        print("Result =", divide(num1, num2))