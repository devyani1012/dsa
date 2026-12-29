#45, 12, 78, 23, 9, 56
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
def binary_sort(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            return mid
        elif key>arr[mid]:
            low =mid +1
        else:
            high= mid -1
    return -1
arr=[45, 12, 78, 23, 9, 56,70]
print("original arr:",arr)

bubble_sort(arr)
print("sorted arr:",arr)

key=23
result=binary_sort(arr,key)
if result!=-1:
    print("element at index:",result)
else:
    print("not found")