arr=[1,2,3,4,5,6,7,8,9,10]
n=len(arr)
x=arr[n//2]
print(x)
arr.sort()
if n%2==0:
    median = (x-1+x)/2
else:
    median=x
print("median:",median)
