class Solution:
    def isAnagram(self, s: str,t: str) -> bool:
        dict={}
        for char in s:
            if char in dict:
                dict[char] += 1
            else:
                dict[char] = 1
        print(dict)
        for char in t:
            if char in dict:
                dict[char] -= 1
            elif char not in dict:
                return False
        if all(val == 0 for val in dict.values()):
            return True
        return False


sol = Solution()
s = "a"
t = "ab"
print(sol.isAnagram(s,t))


        

