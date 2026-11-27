traffic_light  = input("enter traffic light colour")

match traffic_light :
    case "red" :
        print("stop") 
    case "yellow" :
        print("be ready")
    case "green" :
        print("go")
    case _:
        print("invalid input")