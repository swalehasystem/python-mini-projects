#A program that records expenses,organizes them by category and calculates total spending.
expenses=[]
while True:
    print("\n------- Expense Tracker--------")
    print("1.Add transaction")
    print("2.View all transactions")
    print("3.Total Expenses")
    print("4.Category-wise expenses")
    print("5.Exit")
    try:
        option=int(input("Choose an option:"))
        if option==5:
            print("Exit!Thank You..")
            break
        elif option==1:
            description=input("Enter a description:")
            amount=float(input("Enter an amount:"))
            category=input("Enter a category:")
            expense={
                    "description":description,
                    "amount":amount,
                    "category":category
                    }
            expenses.append(expense)
            print("Expense Added Successfully!")
        elif option==2:
            if (len(expenses))==0:
                print("No expaneses recorded.")
            else:
                print("Sr.No Description Amount Category")
                for i,expense in enumerate(expenses,start=1):
                    print(f"{i}.{expense["description"]} -Rs.{expense["amount"]} -{expense["category"]}")
            print(expenses)
        elif option==3:
            if (len(expenses))==0:
                print("No expaneses recorded.")
                print("Total=0")
            else:
                total=0
                for expanse in expenses:
                    total=total+expense["amount"]
                print("Total Expenses:",total)
        elif option==4:
            category_total={}
            if (len(expenses))==0:
                print("No expaneses recorded.")
            else:
                for expense in expenses:
                    category=expanse["category"]
                    amount=expanse["amount"]
                    if category in category_total:
                        category_total[category]+=amount
                    else:
                        category_total[category]=amount
                for category,amount in category_total.items():
                    print(category,":",amount)
        else:
            print("Invalid Option!")
    except ValueError:
        print("Invalid Option! Please enter a valid option.")
    