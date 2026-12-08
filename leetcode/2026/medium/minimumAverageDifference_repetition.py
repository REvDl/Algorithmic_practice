


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        right_sum, left_sum = sum(nums), 0
        n = len(nums)
        ans = 0
        min_diff = float('inf')
        for i in range(n):
            left_sum += nums[i]
            right_sum -= nums[i]
            right_avg = right_sum // (n - i - 1) if i != n - 1 else 0
            diff = abs((left_sum // (i + 1)) - right_avg)
            if diff < min_diff:
                min_diff = diff
                ans = i
        return ans


obj = Solution()
nums = [2,5,3,9,5,3]
print(obj.minimumAverageDifference(nums))
