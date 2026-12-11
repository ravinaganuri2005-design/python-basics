
# find the missing number
numberss = [1,2,3,5,6,7,8,9,10]
sum = 0
second_sum = 0
for i in numberss:
    sum = sum + i
for  j in range(1,11):
    
    second_sum = second_sum + j

result = second_sum - sum
print("using two for loops to find out the missing numbers",result) 


# using maths formula for missing number
# optimal solutin for finding the missing number
numbers = [1,2,3,5,6,7,8,9,10]
n = 10
actual_sum = 0
for i in numbers:
    actual_sum += i
expected_sum =n * (n + 1) // 2
missing = expected_sum - actual_sum
print("using maths formula for missing number",missing)



#better aproach
def better_missing_number(n,num):
    convert_set = set(num)
    for i in range(n+1):
        if i not in convert_set:
            return i

n = 4
num =[0,4,3,2]
result1 =(better_missing_number(n,num))
print("better aproach result missing number",result1)
