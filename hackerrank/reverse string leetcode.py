#reverse a string without using another variable
class Solution:
    def reverseString(self, s: list[str]) -> None:
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
# Test the solution
s = ["h", "e", "l", "l", "o"]
obj = Solution()
obj.reverseString(s)
print(s)
