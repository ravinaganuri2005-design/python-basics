#liniar search problem the index of first occurence liniar search
class solution:
    def liniar_search(self,nums,target):
        for index, value in enumerate(nums):
            if value == target:
                return index
                
        return -1
nums = [2,3,5,2,8]
target = 0
obj = solution()
result = obj.liniar_search(nums,target)
print("number is occur!! ",result)
