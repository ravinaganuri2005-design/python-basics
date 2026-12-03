# #count the odd numbers in an array

class solution1:
    def  count_odd_number(self,arr,n):
        count = 0
        for i in range(n):
            if arr[i] % 2 != 0:
                count = count + 1
        return count
n = 6
arr =[1,2,1,1,5,1]
obj = solution1()
result = obj.count_odd_number(arr,n)
print("the odd number in array is ",result)
