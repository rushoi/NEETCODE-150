class Solution:
    def isAnagram(self, s: str,t: str) -> bool:
        dict = {}
        for i in s:
            if i in dict:
                dict[i] += 1
            else:
                dict[i] = 1
        for i in t:
            if i in dict:
                dict[i] -= 1
            else:
                return False
        if all(val == 0 for val in dict.values()):
            return True
        else:
            return False

sol = Solution()
s = "ab"
t = "a"
print(sol.isAnagram(s,t))
