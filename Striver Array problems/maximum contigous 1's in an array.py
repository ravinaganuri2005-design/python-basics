#Max Consecutive Ones and leetcode 485
def max_consecutive(nums:list[int]):
    count = 0
    max_count = 0
    for i in range(len(nums)):
        if nums[i] == 1:
            count = count +1
        else:
            count = 0
        max_count = max(count,max_count)
    return max_count
nums = [1,1,0,1,0,1,0,1,1,1,0]
result3 = max_consecutive(nums)
print("maximum consecutive 1's ",result3)
