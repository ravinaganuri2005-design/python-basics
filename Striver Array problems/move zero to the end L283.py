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
