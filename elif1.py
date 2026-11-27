temp = int(input("enter your temperature"))

if temp <= 0 and temp <= 10 :
    print("temperature is very frezzing")

elif temp > 10 and temp <= 20:
    print("temperatur is frezzing")
elif temp > 20 and temp <= 30:
    print("temperature is cold")
elif temp > 30 and temp <= 40:
    print("temperature is hot")
else:
    print("temperature is very hot")