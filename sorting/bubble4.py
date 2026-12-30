#arr = [55, 20, 75, 10, 40, 5, 65]
def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr = [55, 20, 75, 10, 40, 5, 65]
print("original:",arr)
bubble_sort(arr)
print("sorted arr:",arr)
