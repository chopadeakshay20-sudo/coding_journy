age=int(input("enter your age :"))

if((age>=0)and(age<=10)):
    print("tikit price is free")
elif((age>=11)and(age<=40)):
    print("tikit price is 1000")
elif((age>=41)and(age<=65)):
    print("tikit price is 700")
else:
    print("tikit price is 500")