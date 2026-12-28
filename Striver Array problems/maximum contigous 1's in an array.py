#Max Consecutive Ones and leetcode 485
# TC is o(n) and SC is o(1)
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


#brute force aproach
# TC is >> o(n)2
# sc is >> o(1)
def brute_concecutive(nums : list):
    max_count = 0
    for i in range(len(nums)):
        count = 0
        for j in range(i,len(nums)):
            if nums[j] == 1:
                count = count + 1
            else:
                break
        max_count = max(max_count,count)
    return max_count
nums = [1,0,1,1,0]
result4 = brute_concecutive(nums)
print("bruteforce aproach for concecutive 1's ",result4)
