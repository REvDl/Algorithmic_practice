from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        cnt = 0
        res = 1
        nums.sort()
        i = 0
        j = -1
        while cnt != 2:
            if abs(nums[i]) > abs(nums[j]):
                res *= nums[i]
                i += 1
            else:
                res *= nums[j]
                j -= 1
            cnt += 1
        return max(res * (-10 ** 5), res * (10 ** 5))


obj = Solution()
nums = [-5,7,0]
print(obj.maxProduct(nums))
