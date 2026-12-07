import secrets #security oriented random value,basically for password characters 

uppercase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase="abcdefghijklmnopqrstuvwxyz"
num="1234567890"
symbols="!@#$%^&*"

#password generate function
def password_generator(length,characters):
    password=""
    for i in range(0,length):
        password=password+secrets.choice(characters) #choice()is the function which will select one chsaracter from the given sequence
    return password
    
while True:
    characters="" #it should start with new string for every iteration
    print("\n====== PASSWORD GENERATOR ======")
    try:
        n=int(input("Enter the length of the password:"))
        if(n<=0):
            print("Invalid length,please enter the valid length")
            continue
        choice=input("Do you want to add uppercase(yes/no):").lower()
        if(choice=="yes"):
            characters=characters+uppercase
        choice=input("Do you want to add lowercase(yes/no):").lower()
        if(choice=="yes"):
            characters=characters+lowercase
        choice=input("Do you want to add numbers(yes/no):").lower()
        if(choice=="yes"):
            characters=characters+num
        choice=input("Do you want to add symbols(yes/no):").lower()
        if(choice=="yes"):
            characters=characters+symbols
        if characters=="":
            print("Please choose at least one category to generate the password.")
            continue
        password = password_generator(n, characters)
        print("\nGenerated Password:", password)
    except ValueError as e:
        print("Inavlid Input!Please give a valid input")
    check=input("Do you want to generate password again(yes/no):")
    if check!="yes":
        break
