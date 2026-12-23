#Merge Sort technique
#this part of the code is devide each part of array 
def merge_sort(arr,low,high):
    if low >= high:
        return 
    mid = (low + high) // 2
    merge_sort(arr,low,mid)
    merge_sort(arr,mid+1,high)
    merge_function(arr,low,mid,high)

# this part of code merging the elements with sorted
def merge_function(arr,low,mid,high):
    temp =[]
    left = low
    right = mid+1
    while(left <=mid and right <=high):
        if (arr[left] <=arr[right]):
            temp.append(arr[left])
            left = left +1
        else:
            temp.append(arr[right])
            right = right +1
    while(left<=mid):
        temp.append(arr[left])
        left = left +1
    while(right<= high):
        temp.append(arr[right])
        right = right + 1

# this loop is copying elements from temp to original array(arr)
    for i in range(len(temp)):
        arr[low + i] = temp[i]
arr = [2,5,6,3,1]
merge_sort(arr, 0, len(arr)-1)
print("merge sort ",arr)

#Time complexity is o(n log n)
#space complexity is auxilary o(n)
