def palindrome(tuple):
    l=len(tuple)-1
    i=0
    while i<l:
        if tuple[i]!=tuple[l]:
            return False
        i+=1
        l-=1
    return True
n=int(input("How many elements do you want to enter? "))
x=[]
for i in range(n):
    element=input("Enter element: ")
    x.append(element)
e=tuple(x)
print("The tuple is: ",e)
if palindrome(e):
    print("The tuple is a palindrome.")
else:
    print("The tuple is not a palindrome.")
    