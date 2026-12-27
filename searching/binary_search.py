#• numbers = [5,9,17,23,25,45,59,63,71,89] print(binary_search(numbers, 59))  # Output: 6 (the index of 59)
def binary_search(arr,key):

    low=0
    high = len(arr) -1

    while low<=high:

        mid =(low + high) //2

        if  arr[mid] ==key:
            return mid

        elif arr[mid]<key:
            low = mid +1

        else:
            high = mid -1
    return -1
arr=[5,9,17,23,25,45,59,63,71,89]
key=59
result= binary_search(arr,key)
if result !=-1:
    print("key found at index ",result)
else:
    print("not found")