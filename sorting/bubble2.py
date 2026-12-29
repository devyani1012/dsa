def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
def binary_search(arr,key):
    low = 0
    high = len(arr)-1

    while low <= high:
        mid =(low + high)

        if arr[mid]==key:
            return mid
        elif key > arr[mid]:
            low = mid + 1
        else:
            high = mid - 1
    return -1

arr = [64, 25, 12, 22, 11, 50]
print("original arr:",arr)

bubble_sort(arr)
print("storted arr:",arr)

key=25
result=binary_search(arr,key)
if result!=-1:
    print("element found at index:",result)
else:
    print("not found")