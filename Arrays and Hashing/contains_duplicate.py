class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False
                    

sol = Solution()
nums = [1,2,3,4]
print(sol.hasDuplicate(nums))
