name=input("enter a name:")
age=int(input("enter your age:"))
if(age>=18):
    print("please enter no.of bags")
    bags=int(input(" enter no of bags"))
    if(bags<=5):
        print("please enter your bag weight")
        bagweight=int(input("enter bag weight:"))
        if(bagweight<30):
            print("enter your vaccination status")
            vaccination=input("enter your vaccaination status:")
            if(vaccination=="yes"):
                print("happy journey")
            else:
                ("you are not eligible for journey")
        else:
            print("over weight")
    else:
        print("your bags are too high")
else:
        print("your age is less so your are not eligible for flight journey")

