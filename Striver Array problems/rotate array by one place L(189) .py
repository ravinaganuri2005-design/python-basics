# Given an integer array nums, rotate the array to the right by k steps. leetcode  189
#brute force solution 
#Time complexity o(n*k)
#space complexity o(1)

def brute_rotate_array(nums:list, k:int):
    for j in range(k):
        temp = nums[n-1]
        for i in range(n-1,0,-1):
            nums[i] = nums[i-1]
        nums[0] = temp
    return nums
nums = [1,2,3,4,5,6,7]
k = 3
n = len(nums)
result5 = brute_rotate_array(nums,k)
print("brute force aproach rotate array ",nums)

