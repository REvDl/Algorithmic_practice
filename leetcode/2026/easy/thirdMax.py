


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums_set = sorted(set(nums))
        return nums_set[-3] if len(nums_set) >= 3 else max(nums_set)

obj = Solution()
nums = [3,2,1]
print(obj.thirdMax(nums))
