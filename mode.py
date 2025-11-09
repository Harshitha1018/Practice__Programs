arr=[1,2,3,1,2,5,6,4,7,8,3,9,1,1,3,4,1,1,1,2]
max_count=0
mode=None
for i in arr:
    count=arr.count(i)
    if count > max_count:
        max_count = count
        mode = i
print("Mode:", mode)

