a=input("enter a name:")
if(a==a[::-1]):
    print("Given word is palindrome")
else:
    print(" given word is not palindrome")
print("the reversed numberis:",a[::-1])