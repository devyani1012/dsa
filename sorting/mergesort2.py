partition_count=0
comparison_count = 0  # count total comparisons
def merge_sort(arr):
    global partition_count,comparison_count
    if len(arr)>1:
        partition_count+=1
        mid=len(arr)//2

        left =arr[:mid]
        right=arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i=j=k=0

        while i< len(left)and j<len(right):
            comparison_count+=1

            if left[i]<right[j]:
                arr[k]=left[i]
                i+=1
            else:
                arr[k]=right[j]
                j+=1
            k+=1

        while i<len(left):
            arr[k]=left[i]
            i+=1
            k+=1

        while j<len(right):
            arr[k]=right[j]
            j+=1
            k+=1

arr=[25,78,95,25,85,1]
merge_sort(arr)
print("sorted arr:",arr)
print("pac",partition_count)
print("coc",comparison_count)