

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        res = 0.0
        for i in range(n):
            mx = mn = nums[i]
            for j in range(i, n):
                mx = max(mx, nums[j])
                mn = min(mn, nums[j])
                res += mx / mn
        return res



obj = Solution()
nums = [1,3,2]
print(obj.extremumRatioSum(nums))
