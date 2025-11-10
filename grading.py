marks=int(input("enter  your marks:"))

if marks<0 and marks>100:
    print("invalid")
elif marks<60:
    print("you got grade D")
elif marks<70 and marks>60:
    print("you got grade C")
elif marks<80 and marks>70:
    print("you got grade B")
elif marks<90 and marks>80:
    print("you got a grade A")
elif marks>90:
    print("you got a grade A++")
else:
    print("you are fail")
