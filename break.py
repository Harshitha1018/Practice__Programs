low,high=input("enter a two numbers:").split("-")
for i in range(int(low),int(high)+1):
    print(i,end="")
    if i%13==0:
        break