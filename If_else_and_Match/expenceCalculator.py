print("Expence Tracker")
rent = float(input("Enter your rent: "))
transport = float(input("Enter your tranport : "))
grocery = float(input("Enter your grocery: "))
shoping = float(input("Enter your shoping expence: "))
other = float(input("Enter your other expence: "))

total = rent + transport + grocery + shoping + other

sallary = int(input("Enter Your Sallary: "))

if total > sallary :
    print("Your Expences are more than your earnings")
elif total == sallary :
    print("Your Expences are equal to your earnings so please try to save some money")
else :
    savings = sallary - total
    print("Nice you have saved = ", savings)