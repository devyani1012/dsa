
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)
def binary_search(arr):
    key=78
    low =0
    high=len(arr)-1

    while low <= high:
        mid = (low + high)//2

        if arr[mid]==key:
            return mid
        elif key > arr[mid]:
            low = mid + 1
        else:
            high = mid -1
    return -1

# Accept array elements
#n = int(input("Enter number of elements: "))

arr = [45, 12, 78, 23, 9, 56]

#for i in range(n):
#    value = int(input("Enter element: "))
 #   arr.append(value)

print("Original Array:", arr)
result=quick_sort(arr)

print("Sorted Array:",result)


result = binary_search(result)
if result != -1:
    print("found",result)
else:
    print("not found")