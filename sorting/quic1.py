#45, 12, 78, 23, 9, 56
def partition(arr,low,high):
    privot =arr[high]
    i = low-1

    for j in range(low,high):
        if arr[j]<privot:
            i=i+1

            arr[i],arr[j]=arr[j],arr[i]
    arr[i+1], arr[high]=arr[high],arr[i+1]
    return i+1
def quick_sort(arr,low,high):
    if low<high:
        pi=partition(arr,low,high)
        quick_sort(arr,low,pi-1)
        quick_sort(arr,pi+1,high)

arr=[45, 12, 78, 23, 9, 5]
print("original ",arr)
quick_sort(arr,0,len(arr)-1)
print("sorted arr",arr)