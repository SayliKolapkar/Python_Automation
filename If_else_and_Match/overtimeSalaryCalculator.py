hours = int(input("Enter the time you worked: "))

rate = 500 
overtime_rate = 700

if hours > 8 :
    overtime = hours - 8
    salary = (8 * rate) + (overtime * overtime_rate)
    print("Your Salary is : ", salary)
    
else : 
    salary = hours * rate
    print("your Salary is : ", salary)
    
