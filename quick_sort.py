import random
def quick_sort(arr, min=0, max=None):
    if max is None:
        max=len(arr)-1
    if min>=max:
        return
    pivot_ind = random.randint(min,max)
    arr[pivot_ind],arr[max] = arr[max],arr[pivot_ind]
    pivot_ind = max
    l,r = min,max-1
    while l<=r:
        if arr[l]>=arr[pivot_ind] and arr[pivot_ind]>arr[r]:
            arr[l],arr[r] = arr[r],arr[l]
            l+=1
            r-=1
        elif arr[l]<arr[pivot_ind]:
            l+=1
        elif arr[pivot_ind]<=arr[r]:
            r-=1
    arr[l],arr[max] = arr[max],arr[l]
    quick_sort(arr,min,l-1)
    quick_sort(arr,l+1,max)

arr = [12,785,14,6,-85,12,-7,32,0,103]
quick_sort(arr)
print(arr)

