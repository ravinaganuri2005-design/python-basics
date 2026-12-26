#largest element in an array
class Solution1:
    def largestElement(self,numss):
        largest =numss[0]
        for i in range(n):
            if numss[i] > largest:
                largest = numss[i]
        return largest
numss =[2,4,2,6,8,-1]
n = len(numss)
obj = Solution1()
result1 = obj.largestElement(numss)
print("largest element is ",result1)
