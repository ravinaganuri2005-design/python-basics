# Isomorphic strings or not
class Solution:
    def isisomorphic(self,s:str,t:str):
        map_st = {}
        map_ts = {}
        for i in range(len(s)):
            if s[i] in map_st:
                if map_st[s[i]] != t[i]:
                    return False
            else:
                map_ts[s[i]] = s[i]
            if t[i] in map_ts:
                if map_ts[t[i]] != t[i]:
                    return False
            else:
                map_ts[t[i]] =s[i]
        return True
s = "aac"
t = "ccb"
obj = Solution()
print(obj.isisomorphic(s,t))
