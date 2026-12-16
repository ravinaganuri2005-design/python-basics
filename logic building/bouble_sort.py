#bouble sort technique
def bobble_sort():
    arr = [5,3,1,8,7,10,2]
    for i in range(len(arr)):
        for j in range(len(arr) -i -1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]

    print(arr)
bobble_sort()
#TC -- o(n2)
#SC -- o(1)

#buble sort technique if array is sorted  optimal solution 
#TC --> o(n)
#SC --> o(1)

def optimize_buble_sort(arr,n):
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                temp = arr[j+1]
                arr[j+1] = arr[j]
                arr[j] = temp
                swapped = True
        if not swapped:
            break
    return arr
arr =[1,2,3,4,5]
n = len(arr)
result6 = optimize_buble_sort(arr,n)
print("optimal solution only array is already sorted" , result6)
