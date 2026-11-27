sp = int(input("enter your starting point"))
ep = int(input("enter your ending point"))
n = int(input("enter your table number"))
table = 0

while sp <= ep:
 table = n*sp
 print(n, "*" ,sp, "=" ,table)
 sp = sp+1
     
    
