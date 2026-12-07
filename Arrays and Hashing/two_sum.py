class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, nums in enumerate(nums):
            difference = target - nums
            if difference in seen:
                return [seen[difference], i]
            seen[nums] = i

sol = Solution()
nums = [2, 7, 11, 15]
target = 13
print(sol.twoSum(nums, target))
