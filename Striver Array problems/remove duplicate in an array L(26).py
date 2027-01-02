#Remove duplicate from sorted array
# time complexity totaly o(n)
# space complexity o(n)
def brute_remove_duplicate(arr):
    seen = set() # o(1)
    unique = []
    for i in range(len(arr)):#o(n)
        if arr[i] not in seen:
            seen.add(arr[i]) #o(1)
            unique.append(arr[i]) #o(n)
    for i in range(len(unique)): # o(k)
        arr[i] = unique[i]

    return len(unique)
arr = [1,1,2,3,3,5,5,6,6]
result8 = brute_remove_duplicate(arr)
print("brute force aproach for remove duplicate ",result8)


#optimal solution
#Time complexity o(n)
# space complexity o(1)
def optimal_remove_duplicate(arr):
    i = 0
    for j in range(len(arr)):
        if arr[j] != arr[i]:
            arr[i+1] = arr[j]
            i = i+1

    return i + 1
arr = [1,1,1,1,1]
result9 = optimal_remove_duplicate(arr)
print("optimal solution for remove duplicate ",result9)
