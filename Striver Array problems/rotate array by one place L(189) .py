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


# Optimal solution 
#time >> o(n)
#space >> o(1)
def optimal_rotate(nums:list, k :int):
    n = len(nums)
    k = k % n

    def optimal_reverse(start,end):
        while start < end:
            nums[start],nums[end] = nums[end],nums[start]
            start = start +1
            end = end -1

    optimal_reverse(0,n-1)
    optimal_reverse(0, k-1)
    optimal_reverse(k,n-1)
nums = [1,2,3,4,5,6]
k = 2
optimal_rotate(nums,k)
print("optimal aproach to rotate array ",nums)
