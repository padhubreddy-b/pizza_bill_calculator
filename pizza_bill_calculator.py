print("welcome to the pizza deliveries")
size=input("enter the size of your pizza(small,medium,large)")
bill=0
if size=='small':
    bill=15
elif size=='medium':
    bill=20
elif size=='large':
    bill=25
else:
    print("you typed wrong")
    exit()
pepperoni=input("do you want pepperoni on your pizza?(yes,no)")
if pepperoni=='yes':
    if size=='small':
        bill+=3
    else:
        bill+=4
extra_cheese=input("do you want extra cheese on your pizza?(yes,no)")
if extra_cheese=='yes':
    bill+=5
print("your final bill is ",bill)