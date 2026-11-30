# remove duplicates from a list

def remove_duplicate(numbers):
    unique = []
    for i in numbers:
        if i not in unique:
            unique.append(i)

    return unique
numbers =[10,80,20,30,20,10,40,50,30,60]
print(remove_duplicate(numbers))
