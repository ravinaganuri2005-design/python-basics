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
