#find the second largest unique number

arr =[20,40,40,60,60,50,10]
first_largest = arr[0]
sec_largest = arr[0]
for i in arr:
    if i > first_largest:
        sec_largest = first_largest
        first_largest = i
    elif i < first_largest and i > sec_largest:
        sec_largest = i
print("the second largest unique number is ",sec_largest)
