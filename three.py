a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
 
if(a>b&a>c):
    print("largest number is a")
elif(b>c):
    print("largest number is b")
else:
    print("largest number is c")