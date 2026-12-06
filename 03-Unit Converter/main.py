#Functions for each converter
 
def km_to_miles(km):
    return km*0.621371

def miles_to_km(miles):
    return miles*1.60934

def kg_to_pounds(kg):
    return kg*2.20462

def pounds_to_kg(pounds):
    return pounds*0.453592

def c_to_f(celsuis):
    return (celsuis*9/5)+32

def f_to_c(fahrenheit):
    return (fahrenheit-32)*5/9

while True:
    print("\n-----UNIT CONVERSION-----")
    print("1.Length Conversion")
    print("2.Weight Conversion")
    print("3.Tempertaure Conversion")
    print("4.Exit")

    choice=int(input("Enter Your Choice:"))

    if choice==4:
        print("Exiting Unit Conversion")
        break

    elif choice==1:
        print("1.Kilometers to miles")
        print("2.Miles to kilometer")
        option=int(input("Enter the option for conversion:"))
        value=float(input("Enter a value:"))
        if option==1:
            result=km_to_miles(value)
            print(f"{value}km={round(result,2)}miles")
        else:
            result=miles_to_km(value)
            print(f"{value}miles={round(result,2)}km")

    elif choice==2:
        print("1.Kilograms to pounds")
        print("2.Pounds to kilograms")
        option=int(input("Enter the option for conversion:"))
        value=float(input("Enter a value:"))
        if option==1:
            result=kg_to_pounds(value)
            print(f"{value}kg={round(result,2)}pounds")
        else:
            result=pounds_to_kg(value)
            print(f"{value}pounds={round(result,2)}kg")

    elif choice==3:
        print("1.Celsius to Fahreneit")
        print("2.Fahreneit to Calsius")
        option=int(input("Enter the option for conversion:"))
        value=float(input("Enter a value:"))
        if option==1:
            result=c_to_f(value)
            print(f"{value}C={round(result,2)}F")
        else:
            result=f_to_c(value)
            print(f"{value}F={round(result,2)}C")
            
    else:
        print("Invalid Choice")
    
        


        
        