#second largest element in an array
class solution2:
    def second_largest_element(self,arr):
        if not arr:
            return None
        largest = arr[0]
        second_largest = None
        for i in range(1,len(arr)):
            if arr[i] > largest:
                second_largest = largest
                largest = arr[i]

            elif arr[i] < largest and(second_largest is None or arr[i] > second_largest):
                second_largest = arr[i]

        return second_largest

arr = [-1,-2,-7]
obj = solution2()
result2 = obj.second_largest_element(arr)
print("second largest element is ", result2)
