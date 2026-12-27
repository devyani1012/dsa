# Function for Bubble Sort
def Bubble_Sort(arr):
    n = len(arr)  # total number of elements

    for i in range(n):  # number of passes
        for j in range(0, n - i - 1):  # compare adjacent elements
            if arr[j] > arr[j + 1]:  # if left element is greater
                # Swap elements
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr  # return sorted array

# Function for Binary Search
def Binary_Search(arr, key):
    low = 0  # starting index
    high = len(arr) - 1  # last index

    while low <= high:  # search till low crosses high
        mid = (low + high) // 2  # middle index

        if arr[mid] == key:  # element found
            return mid  # return index

        elif arr[mid] < key:  # key is greater, search right half
            low = mid + 1

        else:  # key is smaller, search left half
            high = mid - 1

    return -1  # element not found

# Accept array elements from user
n = int(input("Enter number of elements: "))

arr = []  # empty list

for i in range(n):  
    value = int(input("Enter element: "))
    arr.append(value)  # add element in list

print("Original Array:", arr)

# Sort the array using Bubble Sort
Bubble_Sort(arr)

print("Sorted Array:", arr)

# Accept element to search
key = int(input("Enter element to search: "))

# Perform Binary Search on sorted array
result = Binary_Search(arr, key)

if result != -1:  # if found
    print("Element found at index no:", result)
else:  # if not found
    print("Element not found")