time = int(input("Enter the time in 24Hr formar"))

if (time>18 and time<=23) or (time>=0 and time<6) :
    print("Turn on Lights")
else :
    print("Turn off Lights") 