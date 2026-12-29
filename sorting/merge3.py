# 45, 23, 67, 12, 89, 34, 10, 56
partition_count=0
comparsion_count=0
def merge_sort(arr):
    global partition_count,comparsion_count
    if len(arr)>1:
        partition_count+=1
        mid=len(arr)//2

        left=arr[:mid]
        right=arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i=j=k=0
        
        while i<len(left) and j<len(right):
            comparsion_count+=1
            if left[i]< right[j]:
                arr[k]=left[i]
                i +=1
            else:
                arr[k]=right[j]
                j +=1
            k+=1


        while  i <len(left):
            arr[k]=left[i]
            i+=1
            k+=1

        while j <len(right):
            arr[k]=right[j]
            j+=1
            k+=1

arr=[45, 23, 67, 12, 89, 34, 10, 56]
print("original arr:",arr)

merge_sort(arr)
print("sorted arr:",arr)

print("partition count:",partition_count)
print("comparing  count:",comparsion_count)