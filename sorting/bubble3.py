#arr = [35, 10, 65, 20, 5, 45, 30]
def bubble_sort(arr):
    n=len(arr)

    for i  in range(n):
        for j in range (0,n-i-1):
            if arr[j]> arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr = [35, 10, 65, 20, 5, 45, 30]
print("origianl:",arr)

bubble_sort(arr)
print("sorted:",arr)