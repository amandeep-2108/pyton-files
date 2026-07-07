age=int(input("enter a number"))
if age >= 21:
    print("can vote and participate in election")
elif age>=18 and age<21:
    print("eligible only for voting")
else:
    print("eligible for nothing")     