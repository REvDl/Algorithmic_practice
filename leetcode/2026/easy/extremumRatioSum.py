

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        res = 0.0
        for i in range(n):
            for j in range(i, n):
                res += max(nums[i:j + 1]) / min(nums[i:j + 1])
        return res



obj = Solution()
nums = [1,3,2]
print(obj.extremumRatioSum(nums))
