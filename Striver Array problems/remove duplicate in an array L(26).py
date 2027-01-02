

#brute force solution
#Time complexity >> o(n)
#space complexity >> o(1)
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i =0
        for j in range(len(nums)):
            if nums[j] != nums[i]:
                nums[i+1] = nums[j]
                i = i +1
        return i +1
