num=int(input("enter the size of array:"))
arr=[]
print("The elements are:")

for i in range(num):
    arr.append(int(input()))

print("The elements are:")

for i in range(num):
    print(arr[i],end="")
