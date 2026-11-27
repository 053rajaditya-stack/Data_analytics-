nu = int(input("enter your number"))

match nu:
   case d if 0 <= d <= 10:
      print("small")
   case d if 10 < d <= 50:
      print("medium")
   case d if d > 50:
      print("large")


