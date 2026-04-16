command = input("Enter any Command (Start/Stop/Restart) ").lower()

match command :
    case "start":
        print("Machine is Starting....")
    case "stop":
        print("Machine is Stoppping....")
    case "restart":
        print("Machine is Restarting....")
    # case _:
    #     print("Default Case")