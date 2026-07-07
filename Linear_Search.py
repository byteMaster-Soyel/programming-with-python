A = [ ]
n = int(input("Enter number of elements :"))
print("Enter values one by one : ")
for i in range(n):
    num = int(input(f"Enter {i} element :"))
    A.append(num)
print(" Enterd list :",A)
E = int(input("Enter element to saerch :"))
loc = -1
for i in range(len(A)):
    if A[i] == E:
        loc = i

if loc == -1:
    print("The Element is not found")
else:
    print("Element is found at position : ",loc+1)


