A = [ ]
n = int(input("Enter Number elements :"))
print("Enter values one by one : ")
for i in range(n):
    num = int(input(f"Enter {i} element :"))
    A.append(num)
print("Before sorting list is :",A)
A.sort()
print("After sorting list is :",A)

E = int(input("Enter element to saerch :"))

size = len(A)
loc = -1
low = 0
high = size
while low <= high:
    mid = (low + high) // 2
    if A[mid] == E:
        loc = mid
        break
    elif A[mid] < E:
        low = mid + 1
    elif A[mid] > E:
        high = mid - 1

if loc == -1:
    print("The element is not found ")
else:
    print("Element is found at position :",loc+1)


