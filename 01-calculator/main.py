#Functions:It makes the program modular,reusable amd easy to maintain.
#modularity-Divide a large program into smaller parts
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b==0:
        print("Can't Divide by Zero")
    return round(a/b,2) #instead of displaying 3.333333333,it displays 3.33

#Menu
while True:
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Divison")
    print("5.Close")

    choice=int(input("Enter your choice:"))
    
    if(choice==5):
        print("Exiting....")
        break
    if choice not in [1,2,3,4]:
        print("Invalid Choice")
        continue
    
    try:
        a=float(input("Enter a first number:"))
        b=float(input("Enter a second number:"))

        if choice==1:
            print("Addition: ",add(a,b))
        elif choice==2:
            print("Subtraction: ",subtract(a,b))
        elif choice==3:
            print("Multiplication: ",multiply(a,b))
        else:
            print("Division: ",division(a,b))

    except ValueError:
        print("Invalid!!Please enter valid inputs")
        