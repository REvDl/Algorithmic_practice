from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        if n > 1:
            left[1] = 2
            right[-2] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
        ans = max(left)
        for i in range(n):
            if i > 1 and i < n - 1:
                d_left = nums[i - 1] - nums[i - 2]
                if nums[i + 1] - nums[i - 1] == 2 * d_left:
                    ans = max(ans, left[i - 1] + 2)
                else:
                    ans = max(left[i - 1] + 1, right[i + 1] + 1, ans)
            if i > 1 and i < n - 2:
                d_left = nums[i - 1] - nums[i - 2]
                d_right = nums[i + 2] - nums[i + 1]
                if d_left == d_right and nums[i + 1] - nums[i - 1] == 2 * d_left:
                    ans = max(ans, left[i - 1] + right[i + 1] + 1)
            if i > 0 and i < n - 2:
                d_right = nums[i + 2] - nums[i + 1]
                if nums[i + 1] - nums[i - 1] == 2 * d_right:
                    ans = max(right[i + 1] + 2, ans)
            if i > 0:
                ans = max(left[i - 1] + 1, ans) 
            if i < n - 1:
                ans = max(right[i + 1] + 1, ans)
        return ans


obj = Solution()
nums = [9,7,5,10,1]
print(obj.longestArithmetic(nums))
