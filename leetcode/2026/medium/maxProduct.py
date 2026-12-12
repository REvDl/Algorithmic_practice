from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1, max2 = float('-inf'), float('-inf')
        min1, min2 = float('inf'), float('inf')
        for num in nums:
            if num > max1:
                max1, max2 = num, max1
            elif num > max2:
                max2 = num
            if num < min1:
                min1, min2 = num, min1
            elif num < min2:
                min2 = num
        return max(abs(min1 * min2), abs(max1 * max2), abs(min1 * max1)) * 10**5


obj = Solution()
nums = [-5,7,0]
print(obj.maxProduct(nums))
