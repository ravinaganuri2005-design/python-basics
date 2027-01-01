# move zero's at the end of the arrray
#brute force solution
#TC >> O(2n)
#SC >> O(n)

def brute_move_zero(nums):
    non_zero = []
    n = len(nums)
    for i in range(n):
        if nums[i] != 0:
            non_zero.append(nums[i])
    for j in range(len(non_zero)):
        nums[j] = non_zero[j]
    for k in range(len(non_zero),n):
        nums[k] = 0
    return nums

nums = [1,0,3,0,2,0,6,0]
reuslt6 = brute_move_zero(nums)
print("brute force solution for move zero to the end ",reuslt6)



#Optimal solution
#TC >> o(n)
#SC >> o(1)
def optimal_move_zero(arr):
    j = -1
    n = len(arr)
    for i in range(n):
        if arr[i] == 0:
            j = i
        break
     # If there is no zero, the array is already in the right form.
    if j == -1:
        return arr
    for i in range(j+1,n):
        if arr[i] != 0:
            arr[i],arr[j] = arr[j], arr[i]
            j = j+1
    return arr
arr = [1,2,3]
result7 = optimal_move_zero(arr)
print("optimal solution fo move zero to the end ",result7)

