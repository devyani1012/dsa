#[45, 12, 78, 23, 9, 56, 34, 10]
def merge_sort(arr):
    if len(arr)>1:
        mid = len(arr)//2

        left=arr[:mid]
        right=arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i=j=k=0

        while i < len(left) and j < len(right):
            if left[i]<right[j]:
                arr[k]=left[i]
                i+=1

            else:
                arr[k]=right[j]
                j+=1
            k+=1

        while i <len(left):
            arr[k]=left[i]
            i+=1
            k+=1

        while j < len(right):
            arr[k]=right[j]
            j+=1
            k+=1
def binary_search(arr,key):
    low =0
    high=len(arr)-1

    while low<= high:
        mid =(low + high) //2

        if arr[mid]==key:
            return mid
        elif key >arr[mid]:
            low = mid + 1
        else:
            high = mid -1
    return -1
arr= [45, 12, 78, 23, 9, 56, 34, 10]
print("original arr",arr)
merge_sort(arr)
print("sorted arr:",arr)
key=45
result=binary_search(arr,key)
if result!=-1:
    print(" key found at index of :",result)
else:
    print("key not found ")