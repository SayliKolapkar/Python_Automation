device = input("Enter Your Device Name ").lower()

match device :
    case "fan":
        print("Fan is Starting...")
    case "light":
        print("Light is ON...")
    case "ac":
        print("AC is ON...")
    case _:
        print("Device not Detected...")