
#Quik sort technique 
def partition(arr,low,high):
    pivot = arr[low]
    i = low
    j = high
    while i <j:
        while i <= high and  arr[i] <= pivot:
            i += 1
        while j >= low and arr[j] > pivot:
            j -= 1
        if i <j:
            arr[i],arr[j] = arr[j], arr[i]
    arr[low],arr[j] = arr[j],arr[low]
    return j
# recursion function to devide the array around the pivot or partiotion
def quick_sort(arr,low,high):
    if low <high:
        pindex = partition(arr,low,high)
        quick_sort(arr,low, pindex-1)
        quick_sort(arr,pindex+1,high)
arr =[16,2,6,4,6,83,4]
quick_sort(arr,0,len(arr)-1)
print("quick sort technique array >> ",arr)

#Time complexity is >> O(n log n)
#Space complexity is >> partition function :o(1)
                        #recursion (avarage): o(log n)
                        #recurion (worst) : o(n)
