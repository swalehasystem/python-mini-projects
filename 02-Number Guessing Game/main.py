import random 
while True:
    num=random.randint(1,100) #randint-function that generate random integer
    attempts=0
    print("\nWelcome to number guessing game...")
    while True:
        try:
            guess=int(input("Guess the number(1-100):"))
            attempts+=1

            if guess==num:
                print("Congratulations!! You guessed correctly!")
                print("Total trials: ",attempts)
                break
            elif guess>num:
                print("Too High!Try Again")
            else:
                print("Too Low!Try Again")
        except ValueError as e:
            print("Invalid Input! Please enter a number.")
    play_again=input("Do you want to play again(yes/no):")
    play_again=play_again.lower() #Converts YES, Yes, yes into yes
    if play_again!="yes":
        print("Thank You for Playing!")
        break
    
