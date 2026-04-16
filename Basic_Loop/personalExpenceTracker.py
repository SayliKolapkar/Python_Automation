print("Welcome to Personal Expense Tracker")
food = 0.0
transport = 0.0
bills = 0.0
shopping = 0.0
others =0.0

while True :
    print("\n Choose an Option ")
    print("1 Add Expence")
    print("2 Show Summary")
    print("3 Add Expence")
    print("4 Exit")
    
    choice = (input("\nEnter Your Choice: "))
    
    match choice :
        case "1":
            print("\nCategories:Food, Transport, Bills, Shopping, Others")
            category = input("Enter Your Category: ").lower()
            amount = float(input("Enter Amount: "))

            if category == 'food':
                food += amount
            elif category == 'transpot':
                transport += amount
            elif category == 'bills':
                bills += amount
            elif category == 'shopiing':
                shopping += amount
            else:
                others =+ amount 
            
            total = food + transport + bills + shopping + others 
            print(f"{amount} added to {category} category")
        
        case "2":
            print("Showing Summary")
            print(f"Food: {food}")
            print(f"Transport:{transport}")
            print(f"Bills: {bills}")
            print(f"Shopping: {shopping}")
            print(f"Others: {others}")
            print(f"Total Expence: {total}")
            
            if total > 5000:
                print("You spends 5k money this month")
            elif total == 0:
                print("Ypu have not spend any money yet")
            else:
                print("Spend Wisely")
        
        case "3":
            print("Your Data has been exported")
        
        case "4":
            if choice == "4":
                break
        case _:
            print("Please Select Proper Choice")
            
        