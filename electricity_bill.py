units = int(input("please enter the units you used: "))
if(units<50):
    amount = units*2.60
    surchage = 25
elif(units <= 100):
    amount = 130 + ((units - 50)*3.25)
    surchage = 45
elif(units <= 200):
    amount = 130 + 162.50 + ((units - 100)*5.26)
    surchage = 45
else:
    amount = 130 + 162.50 + ((units - 200)*8.45)
    surchage = 75
total = amount + surchage
print("your electricity bill is",total)