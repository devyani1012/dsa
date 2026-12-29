#38, 15, 72, 9, 46, 21, 60, 5
def merge_sort(arr):
    if len(arr)>1:
        mid= len(arr)//2

        left=arr[:mid]
        right=arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i=j=k=0

        while  i < len(left) and j <len(right):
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

        while j<len(right):
            arr[k]=right[j]
            j+=1
            k+=1

            

#38, 15, 72, 9, 46, 21, 60, 5
arr=[38, 15, 72, 9, 46, 21, 60, 5]
print("original arr:",arr)

merge_sort(arr)
print("sorted arr:",arr)