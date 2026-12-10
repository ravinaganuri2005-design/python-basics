#valid anagram or not

# brute force method
def brute_force_anagram(r,p):
    if len(r) != len(p):
        return False
    sort_r = sorted(r)
    sort_p = sorted(p)
    if sort_r == sort_p:
        return True
    return False
r = "anagram"
p = "nagaram"
result2 = brute_force_anagram(r,p)
print("valid anagram!? >> ",result2)


# optimal solution for find the valid anagram or not
def optimal_anagram(r, p):

    if len(r) != len(p):
        return False

    freq = {}

    for ch in r:
        freq[ch] = freq.get(ch, 0) + 1

    for ch in p:
        if ch not in freq or freq[ch] == 0:
            return False

        freq[ch] -= 1

    return True

r = "anagram"
p = "nagaram"
result = optimal_anagram(r, p)
print(result)
